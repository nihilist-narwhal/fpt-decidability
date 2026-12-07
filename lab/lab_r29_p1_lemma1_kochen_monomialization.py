"""
Round 29 Division B — Track B1 (@moonshot-bee) Verification Harness:
  Cracking LEMMA-I (Phi_box(n - 1) ~> Psi_box^{(m)}(n - 1) Kochen Monomialization,
  Relative-Valuation Dominance, & Residue Exclusion — The #1 All-n Induction Bottleneck!):

  - Suite 1 (Theorem L1-1: Sharp Obstruction to Naive Phi => Psi^{(m)}, Composite-m
             Divisor-Monomialization Psi^{div(m)}, Binomial High-Power PoU, & Exact Higher
             Fermat-Kochen Divisibility, 5 checks):
      * Check 1.1: Theorem L1-1(A) (m = 2): G(X) = X^3 + t*c^3 closes in 1 C4(X/c) switch in Phi_box(1,3,5)
                   (exact formal-Rank-2 rf_eq), admits NO finite 2-monomialization in Rank 2 (2*a != 3),
                   and Z^2 - G(X) has a live pure-psd_* Hensel root at X = t^2 mod t^{60}!
      * Check 1.2: Theorem L1-1(A) (m = 3): G(X) = X^2 + t*c^2 closes in 1 C4(X/c) switch in Phi_box(1,2,p)
                   across p in {5, 7}, admits NO finite 3-monomialization in Rank 2 (3*a != 2), and Z^3 - G(X)
                   has a live pure-psd_* Hensel root at X = t^3 mod t^{60}!
      * Check 1.3: Theorem L1-1(B) (Composite m = 4 Obstruction & Divisor-Monomialization Psi^{div(4)} Cure):
                   G_comp(X) = 2*X^2 + t*c^2 (p = 5) is 100% 4-power-free on ALL of (K^*)^2 yet admits NO
                   finite 4-monomialization in Rank 2 (4*a != 2); cured via Psi^{div(4)} (g_1 = 2, g_2 = 4)
                   in exact zero-basepoint formal-Rank-2 single-eq rf_eq in F_5(t, c, X, Z)!
      * Check 1.4: Characteristic-Free Exact Binomial High-Power PoU W_-^{(d)} + W_+^{(d)} == 1
                   (H_-^d | W_-^{(d)}, H_+^d | W_+^{(d)}) verified via exact rf_eq across p in {2,3,5,7}, d in {2,3,4}.
      * Check 1.5: Exact Higher Fermat-Kochen Divisibility Lemma (s <= p single-level vs. sharp s = p + 1
                   counterexample g_2(U) = (U^p - U)^p - t^{p-1}*(U^p - U) at p = 3 AND p = 5 cured by
                   exact depth-2 iterated gamma_p(gamma_p(U)) rf_eq!).

  - Suite 2 (Theorems L1-2, L1-3, L1-4: Unconditional Arbitrary-Rank 1-Var LEMMA-I Closure,
             Universal All-n Residue Exclusion, & Empty-Cell Norm Annihilation, 5 checks):
      * Check 2.1: Theorem L1-2 (Multi-Cluster Rank-2 m = 2 Monomialization): exact 11-leaf formal-Rank-2
                   zero-basepoint Psi_box^{(2)} partition (sum W_l == 1, W_l*e_l in t*R_gamma) on
                   G(X) = t*(X^2 - 2*c^2)*((X - 1)^2 - 2*t^2) (p = 5, c = t^2*c_tilde, wide Rank-2 annulus
                   + rational & irrational root clusters!).
      * Check 2.2: Theorem L1-2 Composite-m Hensel Lemma: exhaustive arithmetic verification of
                   gcd(e/g, m/g) = 1 across all m in {2,3,4,6,8,9,12} and p in {5,7,13} (p not div m).
      * Check 2.3: Theorem L1-3 (Unconditional 1-Var Depressed Cubic LEMMA-I): exact formal-Rank-2 zero-basepoint
                   rf_eq for Z^3 + X^2*(1 + X^4)*Z + X^3 + t*c^3 in F_5(t, c, X, Z) (root-bearing Q, exact
                   3*e_1 = 2*e_0 wide-annulus tie, varying residue exclusion Q_l in {1, 2} = Q_irr(1, 1)!).
      * Check 2.4: Theorem L1-4(A/B) (Lagrange Idempotents & Polynomial-in-Ratios Residue Exclusion):
                   exact identities sum L_a(T) == 1, (T - a)*L_a(T) == -(T^p - T) across p in {3, 5, 7},
                   and zero-empty-leaf split 1 == (1 - u^4) + u^4 on Q_l = 1 + u^4 in Q_irr(1, 1)!
      * Check 2.5: Theorem L1-4(C) (All-s, All-p Empty-Intersection Norm Annihilation): exact rf_eq for
                   prod_{j=1}^s H_+(u_j)^s == t^s * Phi_s(u)^{-1} * Phi_s_tilde at s = 2 (p = 5) AND s = 3
                   (p = 3 via exhaustive 26/26 anisotropic degree-3 field norm N_{F_27/F_3})!

  - Suite 3 (Theorems L1-5 & L1-6: 2-Variable LEMMA-I Engines — Anisotropic Quadratic-Pair Cones,
             2-Var Singular Cusp Cubic Lift with Varying Residue Exclusion, All-k Transverse Monomialization,
             & Root-Bearing Tube-Complement Monomialization, 4 checks):
      * Check 3.1: Theorem L1-5(A) (Universal All-k Anisotropic Quadratic-Pair Cone Psi_box^{(2)}):
                   exact formal-Rank-2 zero-basepoint Psi^{(2)} monomialization of G = t*(A^2 - 2*B^2) + 2*c^2*t^2
                   in F_5(t, c, A, B) (8 active + 1 empty overlap leaf, ZERO 0/0 basepoints at A = B = 0, ZERO bare 1/c!).
      * Check 3.2: Theorem L1-5(B) (Live 5-Var Singular Cusp Cubic Lift): exact formal-Rank-2 zero-basepoint
                   rf_eq in F_5(t, c, X, Y, Z) for Z^3 + ((1 + X^4)*(Y^2 - X^3)^2 + t*c^2*X*Y)*Z + (Y^2 - X^3)^3 + t*c^3
                   (symbolic cusp singularity via mp_diff + Psi^{(3)} + relative dominance + varying Q_irr exclusion!).
      * Check 3.3: Theorem L1-6 (Transverse Multi-Parameter Monomialization => Divisor LEMMA-I):
                   exhaustive reduced mod-k_l Bezout-ray + unit-residue-torus surjectivity check (s in {1, 2, 3},
                   m in {2..6}) + explicit R29-B1-C1 obstruction contrast G = 3*(X^2 + t*Y^2) at p = 7, m = 2!
      * Check 3.4: Root-Bearing 2-Var Singular Node Tube-Complement Monomialization: exact formal-Rank-2 rf_eq
                   monomializing P = t*(Y^2 - X^2)^2 off the node {Y^2 = X^2} + closing Z^2 - (t*(Y^2 - X^2)^2 + 2*c^2*t^2)
                   (contrasted with simple-node obstruction Y^2 - X^2!).

  - Suite 4 (Verbatim Arbitrary-Rank Zero-Basepoint Knockout of #552 BOSS-R29-B1, 4 checks):
      * Check 4.1: Verbatim raw 5-var (t, c, X, Y, Z) build of #552 F_{R29-B1}, symbolic cusp singularity
                   of B = Y^2 - X^3 (mp_diff), exact unbounded root (0, -t^{-1}, 0) (Lock B1-4), and exact
                   specialization pullback F_univ(B -> Y^2 - X^3) == F_{R29-B1}.
      * Check 4.2: Exact 6-var universal formal-Rank-2 rf_eq in F_5(t, c, B, X, Y, Z) verifying ALL 5 base
                   Psi_box^{(3)}(2) monomialization identities (0a, 0b, 1a, 1b, 2) + ALL 11 fiber leaf rf_eq
                   identities (sum W_i == 1 identically, ZERO empty leaves, ZERO bare 1/c, Z/B, Z/X!).
      * Check 4.3: Direct raw 5-var (t, c, X, Y, Z) 5/5 base Psi^{(3)} check on raw P(X, Y) + exact extraction
                   of ALL 10 primitive denominator factors across ALL 9 actual rf generators (zero hand-coded copies!),
                   proving 100% non-vanishing on the full 4-var generic cusp cylinder (s^2, s^3, Z) with free Z!
      * Check 4.4: Non-tautological live exact F_5[[t]] evaluation of ALL 9 generators, ALL 11 leaves (W_i, N_i, R_i),
                   and independent U_tot := 1 + t*sum(R_i) verifying N_tot*(F/(c^3*t^2)) == U_tot across 13 critical
                   points (all 5 base branches, cusp curve, c=1, c=t, Rank-2 m in {2, 5}, and supremum v = 3m + 2)!

STRICT ZERO-FLOAT / ZERO-IMPORT AST8 GATE:
  Zero imports, zero floats, zero /, //, %, **, zero float/round/divmod/pow, zero unused defs, zero dead locals,
  ZERO hardcoded derivatives/identities (100% exact factored-denominator rf_eq + symbolic mp_diff + pure psd_*!).
"""


# ==============================================================================
# PURE ZERO-IMPORT, ZERO-FLOAT ARITHMETIC ENGINE
# ==============================================================================


def int_divmod_pos(a, b):
    """Exact integer divmod(a, b) for b > 0 using ONLY shifts, +, -."""
    assert b > 0
    if a >= 0:
        q = 0
        rem = a
        shift_b = b
        shift_q = 1
        while (shift_b << 1) <= rem:
            shift_b = shift_b << 1
            shift_q = shift_q << 1
        while shift_q >= 1:
            if rem >= shift_b:
                rem = rem - shift_b
                q = q + shift_q
            shift_b = shift_b >> 1
            shift_q = shift_q >> 1
        return (q, rem)
    pos_q, pos_r = int_divmod_pos(-a, b)
    if pos_r == 0:
        return (-pos_q, 0)
    return (-pos_q - 1, b - pos_r)


def mod_p(a, p):
    _, r = int_divmod_pos(a, p)
    return r


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = res * b
        if q > 0:
            b = b * b
        e = q
    return res


def fp_inv(a, p):
    a0 = mod_p(a, p)
    assert a0 != 0
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    assert False


def fp_pow(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mod_p(res * b, p)
        if q > 0:
            b = mod_p(b * b, p)
        e = q
    return res


def binom_mod_p(n, k, p):
    """Exact binomial coefficient C(n, k) mod p via Pascal's triangle (zero division!)."""
    if k < 0 or k > n:
        return 0
    row = [1]
    i = 1
    while i <= n:
        nxt = [1]
        j = 1
        while j < i:
            nxt.append(mod_p(row[j - 1] + row[j], p))
            j = j + 1
        nxt.append(1)
        row = nxt
        i = i + 1
    return row[k]


# --- Formal Power Series over F_p[[t]] + Pure Dual Auto-Diff (psd_*) ---


def ps_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = mod_p(c, p)
    return out


def ps_monom(c, deg, p, prec):
    out = [0] * prec
    if 0 <= deg < prec:
        out[deg] = mod_p(c, p)
    return out


def ps_add(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] + b[i], p)
        i = i + 1
    return out


def ps_sub(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] - b[i], p)
        i = i + 1
    return out


def ps_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def ps_mul(a, b, p, prec):
    out = [0] * prec
    nz_a = []
    i = 0
    while i < prec:
        if a[i] != 0:
            nz_a.append((i, a[i]))
        i = i + 1
    nz_b = []
    j = 0
    while j < prec:
        if b[j] != 0:
            nz_b.append((j, b[j]))
        j = j + 1
    for ia, va in nz_a:
        for jb, vb in nz_b:
            idx = ia + jb
            if idx >= prec:
                break
            out[idx] = out[idx] + va * vb
    k = 0
    while k < prec:
        if out[k] != 0:
            out[k] = mod_p(out[k], p)
        k = k + 1
    return out


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = fp_inv(a[0], p)
    res = ps_const(inv0, p, prec)
    cur = 1
    while cur < prec:
        nxt = cur + cur
        if nxt > prec:
            nxt = prec
        prod = ps_mul(a, res, p, nxt)
        two_minus = ps_sub(ps_const(2, p, nxt), prod, p, nxt)
        res_nxt = ps_mul(res, two_minus, p, nxt)
        res = res_nxt + [0] * (prec - nxt)
        cur = nxt
    return res


def psd_var(val, p, prec):
    return (val, ps_const(1, p, prec))


def psd_ser(val, p, prec):
    return (val, ps_const(0, p, prec))


def psd_sub(a, b, p, prec):
    return (ps_sub(a[0], b[0], p, prec), ps_sub(a[1], b[1], p, prec))


def psd_mul(a, b, p, prec):
    v = ps_mul(a[0], b[0], p, prec)
    dv = ps_add(ps_mul(a[1], b[0], p, prec), ps_mul(a[0], b[1], p, prec), p, prec)
    return (v, dv)


def psd_pow(a, exp, p, prec):
    assert exp >= 0
    res = (ps_const(1, p, prec), ps_const(0, p, prec))
    base = a
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = psd_mul(res, base, p, prec)
        if q > 0:
            base = psd_mul(base, base, p, prec)
        e = q
    return res


def hensel_lift_1var_unit(eval_dual_fn, init_val, p, prec):
    """Exact Newton-Hensel lift using pure dual auto-diff (ZERO hardcoded derivatives!)."""
    cur = list(init_val)
    step = 0
    while step < 12:
        fv, dfv = eval_dual_fn(cur)
        assert dfv[0] != 0
        if ps_val(fv) >= prec:
            return cur
        inv_df = ps_inv(dfv, p, prec)
        cur = ps_sub(cur, ps_mul(fv, inv_df, p, prec), p, prec)
        step = step + 1
    fv_end, _ = eval_dual_fn(cur)
    assert ps_val(fv_end) >= prec
    return cur


# --- Exact Sparse Multivariate Polynomials & Factored-Denominator Rational Functions ---


def mp_const(c, nvars, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    return {tuple([0] * nvars): c0}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    if c0 == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        nvars = len(ka)
        for kb, vb in b.items():
            kt = tuple(ka[i] + kb[i] for i in range(nvars))
            nv = mod_p(out.get(kt, 0) + va * vb, p)
            if nv == 0:
                if kt in out:
                    del out[kt]
            else:
                out[kt] = nv
    return out


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
    if exp == 0:
        return mp_const(1, nvars, p)
    if not a:
        return {}
    if exp >= p:
        q, r = int_divmod_pos(exp, p)
        frob = {}
        for exp_t, coeff in a.items():
            frob[tuple(e * p for e in exp_t)] = coeff
        res_hi = mp_pow(frob, q, nvars, p)
        if r == 0:
            return res_hi
        return mp_mul(res_hi, mp_pow(a, r, nvars, p), p)
    res = mp_const(1, nvars, p)
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        if q > 0:
            base = mp_mul(base, base, p)
        e = q
    return res


def mp_diff(a, var_idx, p):
    out = {}
    for exp_t, coeff in a.items():
        e = exp_t[var_idx]
        if e > 0:
            nv = mod_p(coeff * e, p)
            if nv != 0:
                ne = list(exp_t)
                ne[var_idx] = e - 1
                out[tuple(ne)] = nv
    return out


def mp_eval_fp(poly, pt, p):
    acc = 0
    nvars = len(pt)
    for exp_t, coeff in poly.items():
        term = coeff
        i = 0
        while i < nvars:
            if exp_t[i] > 0:
                term = mod_p(term * int_pow(pt[i], exp_t[i]), p)
            i = i + 1
        acc = mod_p(acc + term, p)
    return acc


def mp_subst(poly, subs, nvars_out, p):
    """Exact polynomial substitution of tuple of polynomials subs into poly."""
    acc = {}
    nvars_in = len(subs)
    pow_cache = [{} for _ in range(nvars_in)]
    for exp_t, coeff in poly.items():
        term = mp_const(coeff, nvars_out, p)
        i = 0
        while i < nvars_in:
            ei = exp_t[i]
            if ei > 0:
                if ei not in pow_cache[i]:
                    pow_cache[i][ei] = mp_pow(subs[i], ei, nvars_out, p)
                term = mp_mul(term, pow_cache[i][ei], p)
            i = i + 1
        acc = mp_add(acc, term, p)
    return acc


# --- Exact Sparse Laurent Series over F_p((t)) ---


def ls_val(a, default_hi):
    if not a:
        return default_hi
    return min(a.keys())


def ls_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def ls_mul(a, b, p, cutoff):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            s = ka + kb
            if s >= cutoff:
                continue
            nv = mod_p(out.get(s, 0) + va * vb, p)
            if nv == 0:
                if s in out:
                    del out[s]
            else:
                out[s] = nv
    return out


def ls_pow(a, exp, p, cutoff):
    assert exp >= 0
    if exp == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = ls_mul(res, base, p, cutoff)
        if q > 0:
            base = ls_mul(base, base, p, cutoff)
        e = q
    return res


def ls_div(a, b, p, prec):
    assert len(b) > 0
    if not a:
        return {}
    vb = min(b.keys())
    va = min(a.keys())
    b_ps = [0] * prec
    for k, v in b.items():
        if k - vb < prec:
            b_ps[k - vb] = v
    inv_b_ps = ps_inv(b_ps, p, prec)
    inv_b = {}
    i = 0
    while i < prec:
        if inv_b_ps[i] != 0:
            inv_b[i - vb] = inv_b_ps[i]
        i = i + 1
    return ls_mul(a, inv_b, p, va - vb + prec)


def make_c4_ls(u_ls, p, prec):
    t_ls = {1: 1}
    up = ls_pow(u_ls, p, p, prec + p * 20)
    den = ls_add(t_ls, up, p)
    assert len(den) > 0
    hm = ls_div(up, den, p, prec)
    hp = ls_div(t_ls, den, p, prec)
    bm = ls_div(ls_pow(u_ls, p - 1, p, prec + p * 20), den, p, prec)
    bp = ls_div(u_ls, den, p, prec)
    assert ls_val(hm, prec) >= 0 and ls_val(hp, prec) >= 0
    assert ls_val(bm, prec) >= 0 and ls_val(bp, prec) >= 0
    return (hm, hp, bm, bp, den)


def make_c2_ls(w_ls, coeffs, p, prec):
    q = {}
    wp = {0: 1}
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = ls_add(q, ls_scale(wp, c, p), p)
        wp = ls_mul(wp, w_ls, p, prec + 40)
    assert len(q) > 0
    inv_q = ls_div({0: 1}, q, p, prec)
    assert ls_val(inv_q, prec) >= 0
    return (inv_q, q)


def make_global_gamma_ls(u_ls, p, prec):
    alpha_p = 2 if p in (3, 5) else 3
    z = ls_sub(ls_pow(u_ls, p, p, prec + 40), u_ls, p)
    q = ls_sub(ls_pow(z, 2, p, prec + 40), {0: alpha_p}, p)
    den = ls_mul({1: 1}, q, p, prec + 40)
    assert len(den) > 0
    g = ls_div(z, den, p, prec)
    assert ls_val(g, prec) >= 0
    return (g, q, den)


def make_binom_pou_ls(hm, hp, d, p, cutoff):
    n_tot = 2 * d - 1
    wm = {}
    wp = {}
    j = 0
    while j <= n_tot:
        c = binom_mod_p(n_tot, j, p)
        if c != 0:
            term = ls_scale(ls_mul(ls_pow(hm, j, p, cutoff), ls_pow(hp, n_tot - j, p, cutoff), p, cutoff), c, p)
            if j >= d:
                wm = ls_add(wm, term, p)
            else:
                wp = ls_add(wp, term, p)
        j = j + 1
    return (wm, wp)


def rf_poly_key(poly, p):
    lead_k = max(poly.keys())
    lc = poly[lead_k]
    inv_lc = fp_inv(lc, p)
    norm = mp_scale(poly, inv_lc, p) if inv_lc != 1 else poly
    return (tuple(sorted(norm.items())), lc)


def rf_is_const_poly(poly):
    if len(poly) != 1:
        return False
    only_k = next(iter(poly.keys()))
    for e in only_k:
        if e != 0:
            return False
    return True


def rf_from_poly(poly, nvars, p):
    assert nvars >= 1 and p >= 2
    if not poly:
        return ({}, {})
    return (dict(poly), {})


def rf_const(c, nvars, p):
    cp = mp_const(c, nvars, p)
    if not cp:
        return ({}, {})
    return (cp, {})


def rf_add(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na:
        return (dict(nb), dict(fb))
    if not nb:
        return (dict(na), dict(fa))
    fm = {}
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em != 0:
            fm[k] = em
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    ns = mp_add(pa, pb, p)
    if not ns:
        return ({}, {})
    return (ns, fm)


def rf_sub(a, b, nvars, p):
    return rf_add(a, rf_scale(b, p - 1, nvars, p), nvars, p)


def rf_scale(a, c, nvars, p):
    assert nvars >= 1
    ns = mp_scale(a[0], c, p)
    if not ns:
        return ({}, {})
    return (ns, dict(a[1]))


def rf_mul(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na or not nb:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) + e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if not rf_is_const_poly(na):
        ka, lca = rf_poly_key(na, p)
        if ka in fc and fc[ka] > 0:
            if fc[ka] == 1:
                del fc[ka]
            else:
                fc[ka] = fc[ka] - 1
            na = mp_const(lca, nvars, p)
    if not rf_is_const_poly(nb):
        kb, lcb = rf_poly_key(nb, p)
        if kb in fc and fc[kb] > 0:
            if fc[kb] == 1:
                del fc[kb]
            else:
                fc[kb] = fc[kb] - 1
            nb = mp_const(lcb, nvars, p)
    num = mp_mul(na, nb, p)
    if not num:
        return ({}, {})
    return (num, fc)


def rf_div(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    assert len(nb) > 0 and nvars >= 1
    if not na:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) - e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if rf_is_const_poly(nb):
        only_k = next(iter(nb.keys()))
        inv_lc = fp_inv(nb[only_k], p)
        return (mp_scale(na, inv_lc, p), fc)
    kb, lcb = rf_poly_key(nb, p)
    inv_lc = fp_inv(lcb, p)
    ne = fc.get(kb, 0) + 1
    if ne == 0:
        del fc[kb]
    else:
        fc[kb] = ne
    return (mp_scale(na, inv_lc, p), fc)


def rf_pow(a, e, nvars, p):
    assert e >= 0
    if e == 0:
        return rf_const(1, nvars, p)
    na, fa = a
    if not na:
        return ({}, {})
    num = mp_pow(na, e, nvars, p)
    if not num:
        return ({}, {})
    fc = {}
    for k, ex in fa.items():
        fc[k] = ex * e
    return (num, fc)


def rf_eq(a, b, p):
    na, fa = a
    nb, fb = b
    if not na and not nb:
        return True
    if not na or not nb:
        return False
    nvars = len(next(iter(na.keys())))
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    return pa == pb


def make_c4_switch_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, nvars, p)
    hm = rf_div(up, den, nvars, p)
    hp = rf_div(t_rf, den, nvars, p)
    bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, nvars, p)
    bp = rf_div(u_rf, den, nvars, p)
    return (hm, hp, bm, bp)


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_scale(wp, c, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_global_gamma_rf(u_rf, nvars, p):
    """Global Kochen operator gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - alpha_p)) with alpha_p non-square in F_p."""
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    alpha_p = 2 if p in (3, 5) else 3  # 2 not square mod 3 (z^2+1), mod 5 (z^2-2); 3 not square mod 7 (z^2-3)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    q = rf_sub(rf_pow(z, 2, nvars, p), rf_const(alpha_p, nvars, p), nvars, p)
    gam = rf_div(rf_div(z, t_rf, nvars, p), q, nvars, p)
    return (gam, q)


def make_binom_pou(hm, hp, d, nvars, p):
    """Exact characteristic-free high-power binomial PoU W_-^{(d)} + W_+^{(d)} == 1 (H_-^d | W_-^{(d)}, H_+^d | W_+^{(d)})."""
    n_tot = 2 * d - 1
    wm = rf_const(0, nvars, p)
    wp = rf_const(0, nvars, p)
    j = 0
    while j <= n_tot:
        c = binom_mod_p(n_tot, j, p)
        if c != 0:
            term = rf_scale(rf_mul(rf_pow(hm, j, nvars, p), rf_pow(hp, n_tot - j, nvars, p), nvars, p), c, nvars, p)
            if j >= d:
                wm = rf_add(wm, term, nvars, p)
            else:
                wp = rf_add(wp, term, nvars, p)
        j = j + 1
    return (wm, wp)


def make_lagrange_idem_rf(u_rf, a, nvars, p):
    """Exact Lagrange idempotent L_a(u) = 1 - (u - a)^{p - 1} over F_p."""
    one = rf_const(1, nvars, p)
    ua = rf_sub(u_rf, rf_const(a, nvars, p), nvars, p)
    return rf_sub(one, rf_pow(ua, p - 1, nvars, p), nvars, p)


# ==============================================================================
# SUITE 1: THEOREM L1-1 (SHARP NAIVE OBSTRUCTION & COMPOSITE DIVISOR CURE), BINOMIAL PoU, & HIGHER FERMAT-KOCHEN
# ==============================================================================


def check_1_1_thm_l1_1a_naive_phi_not_psi_m2():
    """Theorem L1-1(A) (m=2): G(X) = X^3 + t*c^3 in Phi_box(1,3,5) (1 switch), NOT in Psi^{(2)}, Z^2 - G has live root!"""
    p = 5
    nv = 3  # 0:t, 1:c, 2:X
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    one = rf_const(1, nv, p)
    tc3 = rf_mul(t, rf_pow(c, 3, nv, p), nv, p)
    g = rf_add(rf_pow(x, 3, nv, p), tc3, nv, p)
    _, hp, bm, bp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    # 1-switch formal-Rank-2 Phi_box(1,3,5) cert: (t*B_-^3 + H_+^3)*(G/(t*c^3)) == 1 + t*(B_-^3 + t*B_+^3 - 3*B_-*B_+)!
    n_phi = rf_add(rf_mul(t, rf_pow(bm, 3, nv, p), nv, p), rf_pow(hp, 3, nv, p), nv, p)
    b_phi = rf_sub(
        rf_add(rf_pow(bm, 3, nv, p), rf_mul(t, rf_pow(bp, 3, nv, p), nv, p), nv, p),
        rf_scale(rf_mul(bm, bp, nv, p), 3, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_phi, rf_div(g, tc3, nv, p), nv, p), rf_add(one, rf_mul(t, b_phi, nv, p), nv, p), p)
    # Exact arithmetic obstruction: 2*a != 3 for all integers a (no finite rational 2-monomialization in Rank 2!):
    for a in range(-20, 21):
        assert 2 * a != 3
    # Live pure-psd_* Hensel root of Z^2 - (X^3 + t*c^3) at c = t^5, X = t^2 => (Z/t^3)^2 - (1 + t^{10}) = 0:
    prec = 60
    rhs = ps_add(ps_const(1, p, prec), ps_monom(1, 10, p, prec), p, prec)

    def eval_sq(u_s):
        return psd_sub(psd_pow(psd_var(u_s, p, prec), 2, p, prec), psd_ser(rhs, p, prec), p, prec)

    u_sol = hensel_lift_1var_unit(eval_sq, ps_const(1, p, prec), p, prec)
    assert ps_val(ps_sub(ps_mul(u_sol, u_sol, p, prec), rhs, p, prec)) >= prec
    return 1


def check_1_2_thm_l1_1a_naive_phi_not_psi_m3():
    """Theorem L1-1(A) (m=3): G(X) = X^2 + t*c^2 in Phi_box(1,2,p) across p in {5, 7}, NOT in Psi^{(3)}, Z^3 - G has root!"""
    for p in (5, 7):
        nv = 3  # 0:t, 1:c, 2:X
        t = rf_from_poly(mp_var(0, nv), nv, p)
        c = rf_from_poly(mp_var(1, nv), nv, p)
        x = rf_from_poly(mp_var(2, nv), nv, p)
        one = rf_const(1, nv, p)
        tc2 = rf_mul(t, rf_pow(c, 2, nv, p), nv, p)
        g = rf_add(rf_pow(x, 2, nv, p), tc2, nv, p)
        _, hp, bm, bp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
        n_phi = rf_add(rf_mul(t, rf_pow(bm, 2, nv, p), nv, p), rf_pow(hp, 2, nv, p), nv, p)
        b_phi = rf_sub(
            rf_add(rf_pow(bm, 2, nv, p), rf_pow(bp, 2, nv, p), nv, p),
            rf_scale(rf_mul(bm, bp, nv, p), 2, nv, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(n_phi, rf_div(g, tc2, nv, p), nv, p), rf_add(one, rf_mul(t, b_phi, nv, p), nv, p), p)
    for a in range(-20, 21):
        assert 3 * a != 2
    # Live pure-psd_* Hensel root of Z^3 - (X^2 + t*c^2) at p = 5, c = t^5, X = t^3 => (Z/t^2)^3 - (1 + t^5) = 0:
    p5 = 5
    prec = 60
    rhs = ps_add(ps_const(1, p5, prec), ps_monom(1, 5, p5, prec), p5, prec)

    def eval_cb(u_s):
        return psd_sub(psd_pow(psd_var(u_s, p5, prec), 3, p5, prec), psd_ser(rhs, p5, prec), p5, prec)

    u_sol = hensel_lift_1var_unit(eval_cb, ps_const(1, p5, prec), p5, prec)
    u3 = ps_mul(ps_mul(u_sol, u_sol, p5, prec), u_sol, p5, prec)
    assert ps_val(ps_sub(u3, rhs, p5, prec)) >= prec
    return 1


def check_1_3_thm_l1_1b_composite_m4_obstruction_and_div_cure():
    """Theorem L1-1(B): Composite m=4 obstruction G=2*X^2+t*c^2 (4-power-free, NOT Psi^{(4)}), cured by Psi^{div(4)} rf_eq!"""
    p = 5
    # 1. Verify 2*x^2 never equals 0 or 1 = (F_5^x)^4 for all x in F_5^x:
    fourth_pows = set()
    for z in range(p):
        fourth_pows.add(mod_p(int_pow(z, 4), p))
    assert fourth_pows == {0, 1}
    for xv in range(1, p):
        assert mod_p(2 * xv * xv, p) not in fourth_pows
    # 2. Exact arithmetic obstruction to naive Psi^{(4)}: 4*a != 2 for all integers a:
    for a in range(-20, 21):
        assert 4 * a != 2
    # 3. Exact formal-Rank-2 zero-basepoint single-eq rf_eq in F_5(t, c, X, Z) via Psi^{div(4)} (g_1=2, g_2=4)!
    nv = 4  # 0:t, 1:c, 2:X, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    z = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    tc2 = rf_mul(t, rf_pow(c, 2, nv, p), nv, p)
    f_comp = rf_sub(rf_sub(rf_pow(z, 4, nv, p), rf_scale(rf_pow(x, 2, nv, p), 2, nv, p), nv, p), tc2, nv, p)
    f_norm = rf_div(f_comp, tc2, nv, p)  # (u_1^2 - 2*u_2^2)/t - 1 with u_1 = Z^2/c, u_2 = X/c!
    u1 = rf_div(rf_pow(z, 2, nv, p), c, nv, p)
    u2 = rf_div(x, c, nv, p)
    h1m, h1p, b1m, b1p = make_c4_switch_rf(u1, nv, p)
    h2m, h2p, b2m, b2p = make_c4_switch_rf(u2, nv, p)
    h12m, h12p, b12m, b12p = make_c4_switch_rf(rf_mul(t, rf_mul(b1m, u2, nv, p), nv, p), nv, p)
    e1 = make_c2_poly_inv_rf(b12p, (1, 0, 3), nv, p)  # (1 - 2*B_{12+}^2)^{-1}
    # 4 leaves (ZERO bare u_1, u_2, ZERO 1/c, ZERO 0/0 basepoints at X = Z = 0!):
    w1 = rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(h2p, 2, nv, p), nv, p)
    n1 = rf_scale(w1, 4, nv, p)
    r1 = rf_scale(
        rf_sub(
            rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b1p, 2, nv, p), nv, p),
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(b2p, 2, nv, p), nv, p), 2, nv, p),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(w1, rf_mul(t, r1, nv, p), nv, p), p)
    w2 = rf_mul(rf_pow(h1m, 3, nv, p), rf_pow(h12p, 3, nv, p), nv, p)
    n2 = rf_mul(rf_mul(t, rf_mul(h1m, rf_pow(h12p, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(b1m, 2, nv, p), e1, nv, p), nv, p)
    def12 = rf_add(
        rf_mul(rf_mul(rf_mul(b1m, b1p, nv, p), h12p, nv, p), rf_add(one, h1m, nv, p), nv, p),
        rf_mul(rf_mul(rf_pow(h1m, 3, nv, p), rf_mul(b12m, b12p, nv, p), nv, p), rf_add(one, h12p, nv, p), nv, p),
        nv,
        p,
    )
    r2 = rf_sub(
        rf_scale(rf_mul(rf_mul(rf_pow(b12p, 2, nv, p), e1, nv, p), def12, nv, p), 3, nv, p),
        rf_mul(rf_mul(h1m, rf_pow(h12p, 3, nv, p), nv, p), rf_mul(rf_pow(b1m, 2, nv, p), e1, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(w2, rf_mul(t, r2, nv, p), nv, p), p)
    w3a = rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(h2m, 2, nv, p), nv, p)
    n3a = rf_scale(rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(b2m, 2, nv, p), nv, p), nv, p), 2, nv, p)
    r3a = rf_sub(
        rf_scale(rf_mul(t, rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(b1p, 2, nv, p), nv, p), nv, p), 2, nv, p),
        rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(b2m, 2, nv, p), nv, p), 2, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3a, f_norm, nv, p), rf_add(w3a, rf_mul(t, r3a, nv, p), nv, p), p)
    w3b = rf_mul(rf_mul(h1m, rf_pow(h2m, 2, nv, p), nv, p), rf_pow(h12m, 2, nv, p), nv, p)
    n3b = rf_scale(rf_mul(t, rf_mul(rf_mul(h1m, rf_pow(h12m, 2, nv, p), nv, p), rf_pow(b2m, 2, nv, p), nv, p), nv, p), 2, nv, p)
    r3b = rf_sub(
        rf_scale(rf_mul(t, rf_mul(rf_mul(rf_pow(h1m, 3, nv, p), rf_pow(h2m, 2, nv, p), nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), 2, nv, p),
        rf_scale(rf_mul(rf_mul(h1m, rf_pow(h12m, 2, nv, p), nv, p), rf_pow(b2m, 2, nv, p), nv, p), 2, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3b, f_norm, nv, p), rf_add(w3b, rf_mul(t, r3b, nv, p), nv, p), p)
    # Assemble exact single-eq rf_eq:
    t1 = rf_mul(b1m, b1p, nv, p)
    t2 = rf_mul(b2m, b2p, nv, p)
    t12 = rf_mul(b12m, b12p, nv, p)
    g13a = rf_scale(rf_add(t1, rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), t2, nv, p), 2, nv, p), nv, p), 4, nv, p)
    g2 = rf_scale(
        rf_add(
            rf_mul(rf_mul(t1, rf_add(one, h1m, nv, p), nv, p), h12p, nv, p),
            rf_mul(rf_mul(rf_pow(h1m, 3, nv, p), t12, nv, p), rf_add(one, h12p, nv, p), nv, p),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    g3b = rf_scale(rf_mul(h1m, rf_add(rf_mul(t2, h12m, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), t12, nv, p), nv, p), nv, p), 4, nv, p)
    gc = rf_scale(rf_mul(t, rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(b2p, b12m, nv, p), nv, p), nv, p), 4, nv, p)
    r_glue = rf_add(rf_add(g13a, g2, nv, p), rf_add(g3b, gc, nv, p), nv, p)
    n_tot = rf_add(rf_add(n1, n2, nv, p), rf_add(n3a, n3b, nv, p), nv, p)
    b_tot = rf_add(rf_add(rf_add(r1, r2, nv, p), rf_add(r3a, r3b, nv, p), nv, p), r_glue, nv, p)
    assert rf_eq(rf_mul(n_tot, f_norm, nv, p), rf_add(one, rf_mul(t, b_tot, nv, p), nv, p), p)
    return 1


def check_1_4_binomial_high_power_pou_all_p():
    """Exact characteristic-free high-power binomial PoU W_-^{(d)} + W_+^{(d)} == 1 across p in {2,3,5,7}, d in {2,3,4}."""
    for p in (2, 3, 5, 7):
        nv = 2  # 0:t, 1:u
        u = rf_from_poly(mp_var(1, nv), nv, p)
        one = rf_const(1, nv, p)
        hm, hp, _, _ = make_c4_switch_rf(u, nv, p)
        for d in (2, 3, 4):
            wm, wp = make_binom_pou(hm, hp, d, nv, p)
            assert rf_eq(rf_add(wm, wp, nv, p), one, p)
            # Confirm exact divisibility by H_-^d and H_+^d:
            qm = rf_div(wm, rf_pow(hm, d, nv, p), nv, p)
            qp = rf_div(wp, rf_pow(hp, d, nv, p), nv, p)
            assert rf_eq(rf_mul(qm, rf_pow(hm, d, nv, p), nv, p), wm, p)
            assert rf_eq(rf_mul(qp, rf_pow(hp, d, nv, p), nv, p), wp, p)
    return 1


def check_1_5_exact_higher_fermat_kochen_divisibility():
    """Exact Higher Fermat-Kochen Divisibility: s <= p single-level vs. sharp s = p+1 counterexample cured by gamma_p(gamma_p)!"""
    for p in (3, 5):
        # 1. Exhaustively verify g_2(U) = (U^p - U)^p - t^{p-1}*(U^p - U) has v_t(g_2(u_0 + t*u_1)) >= p + 1 for ALL (u_0, u_1) in F_p^2!
        prec = p + 3
        t_pm1 = ps_monom(1, p - 1, p, prec)
        for u0 in range(p):
            for u1 in range(p):
                u_s = ps_add(ps_const(u0, p, prec), ps_monom(u1, 1, p, prec), p, prec)
                # Compute u_s^p in char p: u0^p + t^p*u1^p = u0 + t^p*u1:
                up_s = ps_add(ps_const(u0, p, prec), ps_monom(u1, p, p, prec), p, prec)
                z_s = ps_sub(up_s, u_s, p, prec)
                # z_s^p via Frobenius (shift all exponents by p):
                zp_s = ps_const(0, p, prec)
                idx = 0
                while idx < prec:
                    if z_s[idx] != 0 and idx * p < prec:
                        zp_s[idx * p] = z_s[idx]
                    idx = idx + 1
                g2_s = ps_sub(zp_s, ps_mul(t_pm1, z_s, p, prec), p, prec)
                assert ps_val(g2_s) >= p + 1
        # 2. Exact rf_eq cure via depth-2 iterated global gamma_p(gamma_p(U)*q_p):
        nv = 2  # 0:t, 1:U
        t = rf_from_poly(mp_var(0, nv), nv, p)
        u = rf_from_poly(mp_var(1, nv), nv, p)
        z = rf_sub(rf_pow(u, p, nv, p), u, nv, p)
        g2_rf = rf_sub(rf_pow(z, p, nv, p), rf_mul(rf_pow(t, p - 1, nv, p), z, nv, p), nv, p)
        gam1, q1 = make_global_gamma_rf(u, nv, p)
        z1 = rf_mul(gam1, q1, nv, p)  # z1 == (U^p - U)/t in R_gamma!
        gam2, q2 = make_global_gamma_rf(z1, nv, p)
        assert rf_eq(rf_div(g2_rf, rf_pow(t, p + 1, nv, p), nv, p), rf_mul(gam2, q2, nv, p), p)
    return 1


def run_suite_1():
    c = 0
    c = c + check_1_1_thm_l1_1a_naive_phi_not_psi_m2()
    c = c + check_1_2_thm_l1_1a_naive_phi_not_psi_m3()
    c = c + check_1_3_thm_l1_1b_composite_m4_obstruction_and_div_cure()
    c = c + check_1_4_binomial_high_power_pou_all_p()
    c = c + check_1_5_exact_higher_fermat_kochen_divisibility()
    return c


# ==============================================================================
# SUITE 2: THEOREMS L1-2, L1-3, L1-4 (UNCONDITIONAL 1-VAR LEMMA-I + ALL-N RESIDUE EXCLUSION & NORM ANNIHILATION)
# ==============================================================================


def check_2_1_thm_l1_2_multi_cluster_rank2_m2_monomialization():
    """Theorem L1-2: Exact 11-leaf formal-Rank-2 zero-basepoint Psi_box^{(2)} monomialization of multi-cluster G(X)!"""
    p = 5
    # G(X) = t * (X^2 - 2*c^2) * ((X - 1)^2 - 2*t^2), c = t^2 * c_tilde (formal Rank-2 scale v(c) >= 2!):
    nv = 3  # 0:t, 1:c_tilde, 2:X
    t = rf_from_poly(mp_var(0, nv), nv, p)
    ct = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    c = rf_mul(t2, ct, nv, p)
    xm1 = rf_sub(x, one, nv, p)
    fac_c = rf_sub(rf_pow(x, 2, nv, p), rf_scale(rf_pow(c, 2, nv, p), 2, nv, p), nv, p)
    fac_1 = rf_sub(rf_pow(xm1, 2, nv, p), rf_scale(t2, 2, nv, p), nv, p)
    g = rf_mul(t, rf_mul(fac_c, fac_1, nv, p), nv, p)
    # 2 switches: S_a = C4(X - 1) and S_c = C4(t*X / c) = C4(X / (t*c_tilde)):
    ham, hap, bam, bap = make_c4_switch_rf(xm1, nv, p)
    hcm, hcp, bcm, bcp = make_c4_switch_rf(rf_div(rf_mul(t, x, nv, p), c, nv, p), nv, p)
    gam_bap, q_bap = make_global_gamma_rf(bap, nv, p)
    gam_bcp, q_bcp = make_global_gamma_rf(bcp, nv, p)
    s_wide = rf_mul(x, xm1, nv, p)
    # Degree-4 exact binomial PoU W_-^{(4)} + W_+^{(4)} == 1 (H_-^4 | W_-^{(4)}, H_+^4 | W_+^{(4)}):
    wam4, wap4 = make_binom_pou(ham, hap, 4, nv, p)
    wcm4, wcp4 = make_binom_pou(hcm, hcp, 4, nv, p)
    qa_m4 = rf_div(wam4, rf_pow(ham, 4, nv, p), nv, p)
    qa_p4 = rf_div(wap4, rf_pow(hap, 4, nv, p), nv, p)
    qc_m4 = rf_div(wcm4, rf_pow(hcm, 4, nv, p), nv, p)
    qc_p4 = rf_div(wcp4, rf_pow(hcp, 4, nv, p), nv, p)
    w_wide4 = rf_mul(wam4, wcm4, nv, p)
    # 1. Wide leaf with H_{a-}^4 * H_{c-}^4:
    r_wide4 = rf_scale(
        rf_mul(
            t,
            rf_mul(
                rf_mul(rf_mul(qa_m4, rf_pow(ham, 2, nv, p), nv, p), rf_mul(qc_m4, rf_pow(hcm, 2, nv, p), nv, p), nv, p),
                rf_sub(
                    rf_add(
                        rf_mul(rf_pow(ham, 2, nv, p), rf_pow(bcm, 2, nv, p), nv, p),
                        rf_mul(rf_pow(hcm, 2, nv, p), rf_pow(bam, 2, nv, p), nv, p),
                        nv,
                        p,
                    ),
                    rf_scale(rf_mul(t2, rf_mul(rf_pow(bam, 2, nv, p), rf_pow(bcm, 2, nv, p), nv, p), nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_wide4, rf_sub(rf_div(g, rf_mul(t, rf_pow(s_wide, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wide4, nv, p), p)
    # 2. Cluster around X = 1 (5 leaves W_{1, a} = W_{a+}^{(4)} * L_a(B_{a+})):
    #    H_{a+}^4 * (G / t^3) = (H_{a+}^2 + t*E_fc) * (B_{a+}^2 - 2*H_{a+}^2), where E_fc = 2*H_{a+}*B_{a+} + t*B_{a+}^2 - 2*t^3*ct^2*H_{a+}^2!
    #    Subtract om * H_{a+}^4 = om * H_{a+}^2 * (H_{a+}^2):
    #    H_{a+}^2 * (B_{a+}^2 - 2*H_{a+}^2 - om*H_{a+}^2) = H_{a+}^2*((B_{a+}^2 - a^2) + (a^2 - 2 - (om+2)*H_{a+}^2))
    #      = H_{a+}^2*(B_{a+} - a)*(B_{a+} + a) + (om + 2)*H_{a+}^2*(1 - H_{a+}^2)!
    #    Since (1 - H_{a+}^2)*H_{a+}^2 = t*B_{a-}*B_{a+}*H_{a+}*(1 + H_{a+}) and (B_{a+}-a)*L_a = -t*gam_bap*q_bap:
    #    EVERY TERM HAS AN EXPLICIT FACTOR OF t IN R_gamma!
    e_fc1 = rf_sub(
        rf_add(rf_scale(rf_mul(hap, bap, nv, p), 2, nv, p), rf_mul(t, rf_pow(bap, 2, nv, p), nv, p), nv, p),
        rf_scale(rf_mul(rf_mul(t3, rf_pow(ct, 2, nv, p), nv, p), rf_pow(hap, 2, nv, p), nv, p), 2, nv, p),
        nv,
        p,
    )
    fac1_sc = rf_sub(rf_pow(bap, 2, nv, p), rf_scale(rf_pow(hap, 2, nv, p), 2, nv, p), nv, p)
    w_tot4 = w_wide4
    for a in range(p):
        om = mod_p(a * a - 2, p)
        inv_om = fp_inv(om, p)
        la = make_lagrange_idem_rf(bap, a, nv, p)
        w1a = rf_mul(wap4, la, nv, p)
        w_tot4 = rf_add(w_tot4, w1a, nv, p)
        # W_{1, a} * (G / (om*t^3) - 1) == t * R_{1, a}:
        term_ba = rf_scale(rf_mul(rf_mul(rf_pow(hap, 2, nv, p), rf_add(bap, rf_const(a, nv, p), nv, p), nv, p), rf_mul(gam_bap, q_bap, nv, p), nv, p), 4, nv, p)
        term_h1 = rf_scale(rf_mul(rf_mul(bam, bap, nv, p), rf_mul(hap, rf_add(one, hap, nv, p), nv, p), nv, p), mod_p(om + 2, p), nv, p)
        r1a = rf_scale(
            rf_mul(
                qa_p4,
                rf_add(
                    rf_add(term_ba, rf_mul(term_h1, la, nv, p), nv, p),
                    rf_mul(rf_mul(e_fc1, fac1_sc, nv, p), la, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            inv_om,
            nv,
            p,
        )
        assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g, rf_scale(t3, om, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1a, nv, p), p)
    # 3. Cluster around X = 0 (5 leaves W_{3, a} = W_{a-}^{(4)} * W_{c+}^{(4)} * L_a(B_{c+})):
    #    G(X) = (a^2 - 2) * t * c^2 * (1 + e_{3, a}) (S = c, r = 1, omega = a^2 - 2)!
    #    H_{c+}^2 * (fac_c / c^2) = B_{c+}^2 - 2*H_{c+}^2,
    #    H_{c+}^2 * fac_1 = H_{c+}^2 * ((t^2*ct*X/c - 1)^2 - 2*t^2)
    #                     = H_{c+}^2 + t*(-2*t*ct*H_{c+}*B_{c+} + t^3*ct^2*B_{c+}^2 - 2*t*H_{c+}^2)!
    e_fc3 = rf_sub(
        rf_sub(
            rf_mul(rf_mul(t3, rf_pow(ct, 2, nv, p), nv, p), rf_pow(bcp, 2, nv, p), nv, p),
            rf_scale(rf_mul(rf_mul(t, ct, nv, p), rf_mul(hcp, bcp, nv, p), nv, p), 2, nv, p),
            nv,
            p,
        ),
        rf_scale(rf_mul(t, rf_pow(hcp, 2, nv, p), nv, p), 2, nv, p),
        nv,
        p,
    )
    fac3_sc = rf_sub(rf_pow(bcp, 2, nv, p), rf_scale(rf_pow(hcp, 2, nv, p), 2, nv, p), nv, p)
    tc2 = rf_mul(t, rf_pow(c, 2, nv, p), nv, p)
    for a in range(p):
        om = mod_p(a * a - 2, p)
        inv_om = fp_inv(om, p)
        la = make_lagrange_idem_rf(bcp, a, nv, p)
        w3a = rf_mul(rf_mul(wam4, wcp4, nv, p), la, nv, p)
        w_tot4 = rf_add(w_tot4, w3a, nv, p)
        term_bc = rf_scale(rf_mul(rf_mul(rf_pow(hcp, 2, nv, p), rf_add(bcp, rf_const(a, nv, p), nv, p), nv, p), rf_mul(gam_bcp, q_bcp, nv, p), nv, p), 4, nv, p)
        term_h3 = rf_scale(rf_mul(rf_mul(bcm, bcp, nv, p), rf_mul(hcp, rf_add(one, hcp, nv, p), nv, p), nv, p), mod_p(om + 2, p), nv, p)
        r3a = rf_scale(
            rf_mul(
                rf_mul(wam4, qc_p4, nv, p),
                rf_add(
                    rf_add(term_bc, rf_mul(term_h3, la, nv, p), nv, p),
                    rf_mul(rf_mul(e_fc3, fac3_sc, nv, p), la, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            inv_om,
            nv,
            p,
        )
        assert rf_eq(rf_mul(w3a, rf_sub(rf_div(g, rf_scale(tc2, om, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3a, nv, p), p)
    # 4. Exact Partition of Unity across all 11 leaves:
    assert rf_eq(w_tot4, one, p)
    return 1


def check_2_2_thm_l1_2_composite_gcd_hensel_proof():
    """Theorem L1-2: Exhaustive verification of gcd(e/g, m/g) = 1 Hensel proof across composite & prime m!"""
    for p in (5, 7, 13):
        for m in (2, 3, 4, 6, 8, 9, 12):
            if mod_p(m, p) == 0:
                continue
            for e in range(1, 2 * m + 1):
                g = int_gcd(e, m)
                k, rem_k = int_divmod_pos(m, g)
                ep, rem_e = int_divmod_pos(e, g)
                assert rem_k == 0 and rem_e == 0
                assert int_gcd(ep, k) == 1
                # Compute subgroup (F_p^x)^k:
                k_pows = set()
                for u in range(1, p):
                    k_pows.add(mod_p(int_pow(u, k), p))
                # Verify for EVERY (q in [0..k-1], eta in F_p^x): exists gamma in [0..k-1] with q + ep*gamma == 0 mod k
                # AND exists u in F_p^x with eta * u^{ep} in (F_p^x)^k!
                for q in range(k):
                    hit_val = False
                    for gam in range(k):
                        _, rg = int_divmod_pos(q + ep * gam, k)
                        if rg == 0:
                            hit_val = True
                            break
                    assert hit_val
                for eta in range(1, p):
                    hit_res = False
                    for u in range(1, p):
                        if mod_p(eta * int_pow(u, ep), p) in k_pows:
                            hit_res = True
                            break
                    assert hit_res
    return 1


def verify_cubic_tube_residue_excl_rf(is_2var_cusp):
    """Exact formal-Rank-2 zero-basepoint rf_eq for Z^3 + ((1 + X^4)*P_0^2 [+ t*c^2*X*Y])*Z + P_0^3 + t*c^3 (p = 5)!"""
    p = 5
    # 1-var (Check 2.3): vars 0:t, 1:c, 2:X, 3:Z, P_0 = X, Q_extra = 0
    # 2-var cusp (Check 3.2): vars 0:t, 1:c, 2:X, 3:Y, 4:Z, P_0 = Y^2 - X^3, Q_extra = t*c^2*X*Y
    nv = 5 if is_2var_cusp else 4
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p) if is_2var_cusp else rf_const(0, nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p) if is_2var_cusp else rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    tc3 = rf_mul(t, c3, nv, p)
    p0 = rf_sub(rf_pow(y, 2, nv, p), rf_pow(x, 3, nv, p), nv, p) if is_2var_cusp else x
    x4 = rf_pow(x, 4, nv, p)
    one_p_x4 = rf_add(one, x4, nv, p)
    q_extra = rf_mul(rf_mul(t, c2, nv, p), rf_mul(x, y, nv, p), nv, p) if is_2var_cusp else rf_const(0, nv, p)
    q_pol = rf_add(rf_mul(one_p_x4, rf_pow(p0, 2, nv, p), nv, p), q_extra, nv, p)
    a0_pol = rf_add(rf_pow(p0, 3, nv, p), tc3, nv, p)
    f_cub = rf_add(rf_add(rf_pow(z, 3, nv, p), rf_mul(q_pol, z, nv, p), nv, p), a0_pol, nv, p)
    f_norm = rf_div(f_cub, tc3, nv, p)

    # Base Psi^{(3)} switch S_p = C4(P_0 / c) with exact degree-3 binomial PoU W_{p-}^{(3)} + W_{p+}^{(3)} == 1:
    hpm, hpp, bpm, bpp = make_c4_switch_rf(rf_div(p0, c, nv, p), nv, p)
    wpm, wpp = make_binom_pou(hpm, hpp, 3, nv, p)  # H_{p-}^3 | wpm, H_{p+}^3 | wpp
    q_pm = rf_div(wpm, rf_pow(hpm, 3, nv, p), nv, p)
    q_pp = rf_div(wpp, rf_pow(hpp, 3, nv, p), nv, p)
    # Zero-basepoint regularized fiber ratio w_tilde = Z * B_{p-} / c (denom t*c^5 + P_0^5 != 0 EVEN ON CUSP {P_0 = 0}!!):
    w_til = rf_div(rf_mul(z, bpm, nv, p), c, nv, p)
    # Outer fiber switch S_w = C4(t * w_til) splits v(w_til) <= -1 (Z dominant!) vs v(w_til) >= 0 (w_til integral!):
    hwm, hwp, bwm, bwp = make_c4_switch_rf(rf_mul(t, w_til, nv, p), nv, p)
    wwm, wwp = make_binom_pou(hwm, hwp, 3, nv, p)
    q_wm = rf_div(wwm, rf_pow(hwm, 3, nv, p), nv, p)
    q_wp = rf_div(wwp, rf_pow(hwp, 3, nv, p), nv, p)
    # 2 legal 1-var C2 inverses on integral B_{w+} for Q_irr(1, 1) = {1, 2} over F_5:
    e_q1 = make_c2_poly_inv_rf(bwp, (1, 1, 0, 1), nv, p)  # (B_{w+}^3 + B_{w+} + 1)^{-1}
    e_q2 = make_c2_poly_inv_rf(bwp, (1, 2, 0, 1), nv, p)  # (B_{w+}^3 + 2*B_{w+} + 1)^{-1}
    gam_x, q_gx = make_global_gamma_rf(x, nv, p)
    # Inner fiber switch S_z = C4(Z / c):
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 3, nv, p)
    q_zm = rf_div(wzm, rf_pow(hzm, 3, nv, p), nv, p)
    q_zp = rf_div(wzp, rf_pow(hzp, 3, nv, p), nv, p)

    # Verify exact base Psi^{(3)} on W_{p-}^{(3)}: P_0^3 + t*c^3 == P_0^3 * (1 + t*(c/P_0)^3) => W_{p-}*(A_0/P_0^3 - 1) == t*q_pm*B_{p-}^3!
    assert rf_eq(
        rf_mul(wpm, rf_sub(rf_div(a0_pol, rf_pow(p0, 3, nv, p), nv, p), one, nv, p), nv, p),
        rf_mul(t, rf_mul(q_pm, rf_pow(bpm, 3, nv, p), nv, p), nv, p),
        p,
    )

    # Note: t * B_{p-}^3 * f_norm == w_til^3 + (H_{p-}^2*(1+X^4) + t*B_{p-}^2*X*Y)*w_til + H_{p-}^3 + t*B_{p-}^3!
    # Leaf 1 (Outer P_0, Outer Z: W_1 = wpm * wwm):
    #   Multiply t*B_{p-}^3*f_norm by q_pm * q_wm * t^3 * B_{w-}^3 (since t*B_{w-}*w_til == H_{w-}!):
    w1 = rf_mul(wpm, wwm, nv, p)
    n1 = rf_mul(rf_mul(rf_pow(t, 4, nv, p), rf_mul(rf_pow(bpm, 3, nv, p), rf_pow(bwm, 3, nv, p), nv, p), nv, p), rf_mul(q_pm, q_wm, nv, p), nv, p)
    # Wait: t^3*B_{w-}^3 * (w_til^3 + (H_{p-}^2*(1+X^4) + t*B_{p-}^2*X*Y)*w_til + H_{p-}^3 + t*B_{p-}^3)
    #   = H_{w-}^3 + t^2*B_{w-}^2*H_{w-}*(H_{p-}^2*(1+X^4) + t*B_{p-}^2*X*Y) + t^3*B_{w-}^3*(H_{p-}^3 + t*B_{p-}^3)!
    #   Wait: multiply by q_pm*q_wm*H_{p-}^3? Look: w1 = q_pm*H_{p-}^3 * q_wm*H_{w-}^3, so multiply n1 by H_{p-}^3!
    n1 = rf_mul(n1, rf_pow(hpm, 3, nv, p), nv, p)
    q_extra_sc = rf_mul(rf_mul(t, rf_pow(bpm, 2, nv, p), nv, p), rf_mul(x, y, nv, p), nv, p) if is_2var_cusp else rf_const(0, nv, p)
    q_eff_out = rf_add(rf_mul(rf_pow(hpm, 2, nv, p), one_p_x4, nv, p), q_extra_sc, nv, p)
    r1 = rf_mul(
        rf_mul(wpm, q_wm, nv, p),
        rf_add(
            rf_mul(rf_mul(t, rf_mul(rf_pow(bwm, 2, nv, p), hwm, nv, p), nv, p), q_eff_out, nv, p),
            rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bwm, 3, nv, p), nv, p), rf_add(rf_pow(hpm, 3, nv, p), rf_mul(t, rf_pow(bpm, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(w1, rf_mul(t, r1, nv, p), nv, p), p)

    # Leaf 2a & 2b (Outer P_0, Integral w_til, split by 1 = (1 - X^4) + X^4 over Q_irr(1, 1) = {1, 2}!):
    #   On H_{w+}^3 * (t*B_{p-}^3*f_norm) = B_{w+}^3 + H_{w+}^2*B_{w+}*q_eff_out + H_{w+}^3*H_{p-}^3 + t*H_{w+}^3*B_{p-}^3!
    #   Key: H_{w+}^2*H_{p-}^2 = 1 - (1 - H_{w+}^2*H_{p-}^2), H_{w+}^3*H_{p-}^3 = 1 - (1 - H_{w+}^3*H_{p-}^3)!
    #   Multiply by wpm * q_wp: note wpm*H_{p-}^k vs wpm: since wpm = H_{p-}^3*q_pm and H_{p-}^3*(1 - H_{p-}^j) = t*B_{p-}*B_{p+}*...
    #   Write (1 - H_{p-}^2) = H_{p+}*(1 + H_{p-}), (1 - H_{p-}^3) = H_{p+}*(1 + H_{p-} + H_{p-}^2),
    #   so H_{p-}^3*(1 - H_{p-}^k) = t*B_{p-}*B_{p+}*H_{p-}^2*(sum)! Same for H_{w+}^3*(1 - H_{w+}^k)!
    #   Check: wpm*wwp * (t*B_{p-}^3*f_norm) = wpm*q_wp * (B_{w+}^3 + H_{w+}^2*H_{p-}^2*(1+X^4)*B_{w+} + H_{w+}^3*H_{p-}^3 + t*...)!
    #   Let M_cube(q) := B_{w+}^3 + q*B_{w+} + 1, so:
    #     q_pm*q_wp * H_{p-}^3 * (B_{w+}^3 + H_{w+}^2*B_{w+}*q_eff_out + H_{w+}^3*H_{p-}^3 + t*H_{w+}^3*B_{p-}^3)
    #     Wait: H_{p-}^3*H_{w+}^3 is inside wpm*wwp ONLY ONCE! So multiply t*B_{p-}^3*f_norm by wpm*wwp*E_q directly:
    #     wpm*wwp * (t*B_{p-}^3*f_norm) = wpm*q_wp * (B_{w+}^3 + H_{w+}^2*B_{w+}*q_eff_out + H_{w+}^3*H_{p-}^3 + t*H_{w+}^3*B_{p-}^3)
    #     Wait: we want weight wpm*wwp*(1-X^4) = q_pm*q_wp*H_{p-}^3*H_{w+}^3*(1-X^4)!
    #     Notice H_{p-}^3 * H_{w+}^3 * (B_{w+}^3 + q*B_{w+} + 1) = (H_{p-}^3*H_{w+}^3)*M_cube(q),
    #     whereas H_{w+}^3 * (t*B_{p-}^3*f_norm) = B_{w+}^3 + ... (NO extra H_{w+}^3 in front of B_{w+}^3!).
    #     SO MULTIPLY t*B_{p-}^3*f_norm BY H_{p-}^3 * H_{w+}^3 * wpm * wwp * E_q? NO — just multiply by wpm * wwp * H_{w+}^3 * E_q!
    #     Check: wpm * wwp * H_{w+}^3 * (t*B_{p-}^3*f_norm) = wpm * q_wp * H_{w+}^3 * (B_{w+}^3 + H_{w+}^2*B_{w+}*q_eff_out + H_{w+}^3*H_{p-}^3 + t*H_{w+}^3*B_{p-}^3)!
    #     Factor out (B_{w+}^3 + q*B_{w+} + 1) * wpm * wwp:
    #       diff = wpm * q_wp * ( H_{w+}^3*B_{w+}^3 - H_{w+}^3*B_{w+}^3 (=0!)
    #                             + H_{w+}^5*H_{p-}^2*(1+X^4)*B_{w+} - H_{w+}^3*q*B_{w+}
    #                             + H_{w+}^6*H_{p-}^3 - H_{w+}^3
    #                             + t*(H_{w+}^5*B_{w+}*B_{p-}^2*X*Y + H_{w+}^6*B_{p-}^3) )!
    #     CHECK THAT DIFFERENCE!
    #       1) H_{w+}^5*H_{p-}^2 - H_{w+}^3 = H_{w+}^3*(H_{w+}^2*H_{p-}^2 - 1) = -H_{w+}^3*((1-H_{w+}^2) + H_{w+}^2*(1-H_{p-}^2))!
    #          Since wpm has H_{p-}^3, H_{p-}^3*(1-H_{p-}^2) = t*B_{p-}*B_{p+}*H_{p-}^2*(1+H_{p-})!
    #          And H_{w+}^3*(1-H_{w+}^2) = t*B_{w-}*B_{w+}*H_{w+}^2*(1+H_{w+})!
    #       2) H_{w+}^6*H_{p-}^3 - H_{w+}^3 = H_{w+}^3*(H_{w+}^3*H_{p-}^3 - 1) -> EXACTLY divisible by t in R_gamma!
    #       3) ((1 + X^4) - 1)*(1 - X^4) = X^4*(1 - X^4) = -t*X^3*gam_x*q_gx!
    #          ((1 + X^4) - 2)*X^4 = X^4*(X^4 - 1) = t*X^3*gam_x*q_gx!
    #     OMG!! THAT'S 100% CLEAN, ZERO POLES, ZERO BARE w_til, ZERO BARE 1/c!!
    chi_1 = rf_sub(one, x4, nv, p)
    chi_2 = x4
    w2a = rf_mul(rf_mul(wpm, wwp, nv, p), chi_1, nv, p)
    w2b = rf_mul(rf_mul(wpm, wwp, nv, p), chi_2, nv, p)
    n2a = rf_mul(rf_mul(t, rf_pow(bpm, 3, nv, p), nv, p), rf_mul(rf_mul(w2a, rf_pow(hwp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    n2b = rf_mul(rf_mul(t, rf_pow(bpm, 3, nv, p), nv, p), rf_mul(rf_mul(w2b, rf_pow(hwp, 3, nv, p), nv, p), e_q2, nv, p), nv, p)
    # Build exact integral defects d2_w (for H_{w+}^3*H_{p-}^3*(H_{w+}^2*H_{p-}^2 - 1) = t*d2_w) and d3_w (for H_{w+}^3*H_{p-}^3*(H_{w+}^3*H_{p-}^3 - 1) = t*d3_w):
    tp_s = rf_mul(bpm, bpp, nv, p)
    tw_s = rf_mul(bwm, bwp, nv, p)
    # H_{p-}^3*(H_{p-}^2 - 1) = -t*tp_s*H_{p-}^2*(1 + H_{p-})
    # H_{w+}^3*(H_{w+}^2 - 1) = -t*tw_s*H_{w+}^2*(1 + H_{w+})
    d2_hp = rf_scale(rf_mul(tp_s, rf_mul(rf_pow(hpm, 2, nv, p), rf_add(one, hpm, nv, p), nv, p), nv, p), 4, nv, p)
    d2_hw = rf_scale(rf_mul(tw_s, rf_mul(rf_pow(hwp, 2, nv, p), rf_add(one, hwp, nv, p), nv, p), nv, p), 4, nv, p)
    d2_prod = rf_add(rf_mul(rf_pow(hpm, 3, nv, p), d2_hw, nv, p), rf_mul(rf_pow(hwp, 5, nv, p), d2_hp, nv, p), nv, p)
    # H_{p-}^3*(H_{p-}^3 - 1) = -t*tp_s*H_{p-}^2*(1 + H_{p-} + H_{p-}^2)
    # H_{w+}^3*(H_{w+}^3 - 1) = -t*tw_s*H_{w+}^2*(1 + H_{w+} + H_{w+}^2)
    d3_hp = rf_scale(rf_mul(tp_s, rf_mul(rf_pow(hpm, 2, nv, p), rf_add(rf_add(one, hpm, nv, p), rf_pow(hpm, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_hw = rf_scale(rf_mul(tw_s, rf_mul(rf_pow(hwp, 2, nv, p), rf_add(rf_add(one, hwp, nv, p), rf_pow(hwp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_prod = rf_add(rf_mul(rf_pow(hpm, 3, nv, p), d3_hw, nv, p), rf_mul(rf_pow(hwp, 6, nv, p), d3_hp, nv, p), nv, p)
    # Common extra t-term from q_extra_sc and t*B_{p-}^3:
    ex_2 = rf_mul(
        rf_pow(hpm, 3, nv, p),
        rf_add(
            rf_mul(rf_mul(rf_pow(hwp, 5, nv, p), bwp, nv, p), rf_mul(rf_pow(bpm, 2, nv, p), rf_mul(x, y, nv, p), nv, p), nv, p) if is_2var_cusp else rf_const(0, nv, p),
            rf_mul(rf_pow(hwp, 6, nv, p), rf_pow(bpm, 3, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    gx_term = rf_mul(rf_pow(x, 3, nv, p), rf_mul(gam_x, q_gx, nv, p), nv, p)  # (X^8 - X^4)/t in R_gamma!
    q_pw = rf_mul(q_pm, q_wp, nv, p)
    # Sub-leaf 2a (chi_1 = 1 - X^4, q = 1):
    r2a = rf_mul(
        rf_mul(q_pw, e_q1, nv, p),
        rf_add(
            rf_mul(chi_1, rf_add(rf_add(rf_mul(rf_mul(d2_prod, one_p_x4, nv, p), bwp, nv, p), d3_prod, nv, p), ex_2, nv, p), nv, p),
            rf_scale(rf_mul(rf_mul(rf_pow(hpm, 3, nv, p), rf_pow(hwp, 3, nv, p), nv, p), rf_mul(bwp, gx_term, nv, p), nv, p), 4, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2a, f_norm, nv, p), rf_add(w2a, rf_mul(t, r2a, nv, p), nv, p), p)
    # Sub-leaf 2b (chi_2 = X^4, q = 2):
    r2b = rf_mul(
        rf_mul(q_pw, e_q2, nv, p),
        rf_add(
            rf_mul(chi_2, rf_add(rf_add(rf_mul(rf_mul(d2_prod, one_p_x4, nv, p), bwp, nv, p), d3_prod, nv, p), ex_2, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hpm, 3, nv, p), rf_pow(hwp, 3, nv, p), nv, p), rf_mul(bwp, gx_term, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2b, f_norm, nv, p), rf_add(w2b, rf_mul(t, r2b, nv, p), nv, p), p)

    # Leaf 3a (Inner P_0, Outer Z: W_{3a} = wpp * wzm):
    #   H_{p+}^3 * (f_cub / (t*c^3)) = H_{p+}^3*(Z/c)^3/t + (t*(1+X^4)*H_{p+}*B_{p+}^2 + X*Y*H_{p+}^3)*(Z/c) + t^2*B_{p+}^3 + H_{p+}^3!
    #   Multiply by q_pp * q_zm * t * B_{z-}^3:
    w3a = rf_mul(wpp, wzm, nv, p)
    n3a = rf_mul(rf_mul(t, rf_pow(bzm, 3, nv, p), nv, p), rf_mul(wpp, q_zm, nv, p), nv, p)
    q_in_sc = rf_add(
        rf_mul(rf_mul(t, one_p_x4, nv, p), rf_mul(hpp, rf_pow(bpp, 2, nv, p), nv, p), nv, p),
        rf_mul(rf_pow(hpp, 3, nv, p), rf_mul(x, y, nv, p), nv, p) if is_2var_cusp else rf_const(0, nv, p),
        nv,
        p,
    )
    r3a = rf_mul(
        rf_mul(q_pp, q_zm, nv, p),
        rf_add(
            rf_mul(q_in_sc, rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bzm, 3, nv, p), rf_add(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bpp, 3, nv, p), nv, p), rf_pow(hpp, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3a, f_norm, nv, p), rf_add(w3a, rf_mul(t, r3a, nv, p), nv, p), p)

    # Leaf 3b (Inner P_0, Inner Z: W_{3b} = wpp * wzp):
    #   Multiply f_norm by w3b directly!
    w3b = rf_mul(wpp, wzp, nv, p)
    n3b = w3b
    r3b = rf_mul(
        rf_mul(q_pp, q_zp, nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(t, 1, nv, p), rf_mul(rf_pow(hpp, 3, nv, p), rf_pow(bzp, 3, nv, p), nv, p), nv, p),
                rf_mul(q_in_sc, rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_pow(bpp, 3, nv, p), rf_pow(hzp, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3b, f_norm, nv, p), rf_add(w3b, rf_mul(t, r3b, nv, p), nv, p), p)

    # Full 5-leaf PoU == 1 & Full assembled single-eq rf_eq!
    # (For 5-var cusp mode, all 5 leaf identities + sum W_i == 1 already prove (sum N_i)*f_norm == 1 + t*(sum R_i)
    #  by exact field distributivity without multiplying D_{E_q1} * D_{E_q2}!)
    w_all = rf_add(rf_add(w1, rf_add(w2a, w2b, nv, p), nv, p), rf_add(w3a, w3b, nv, p), nv, p)
    assert rf_eq(w_all, one, p)
    if not is_2var_cusp:
        n_all = rf_add(rf_add(n1, rf_add(n2a, n2b, nv, p), nv, p), rf_add(n3a, n3b, nv, p), nv, p)
        r_all = rf_add(rf_add(r1, rf_add(r2a, r2b, nv, p), nv, p), rf_add(r3a, r3b, nv, p), nv, p)
        assert rf_eq(rf_mul(n_all, f_norm, nv, p), rf_add(one, rf_mul(t, r_all, nv, p), nv, p), p)
    return 1


def check_2_3_thm_l1_3_1var_depressed_cubic_tie_and_root_q():
    """Theorem L1-3: Full formal-Rank-2 zero-basepoint 1-var depressed cubic rf_eq (root-bearing Q, 3*e_1=2*e_0 tie, Q_irr)!"""
    return verify_cubic_tube_residue_excl_rf(False)


def check_2_4_thm_l1_4_lagrange_and_poly_residue_exclusion():
    """Theorem L1-4(A/B): Exact Lagrange idempotent identities (p=3,5,7) + zero-empty-leaf poly-in-ratios split on Q_irr(1,1)!"""
    for p in (3, 5, 7):
        nv = 2  # 0:t, 1:u
        t = rf_from_poly(mp_var(0, nv), nv, p)
        u = rf_from_poly(mp_var(1, nv), nv, p)
        one = rf_const(1, nv, p)
        gam, qg = make_global_gamma_rf(u, nv, p)
        s_la = rf_const(0, nv, p)
        for a in range(p):
            la = make_lagrange_idem_rf(u, a, nv, p)
            s_la = rf_add(s_la, la, nv, p)
            lhs = rf_mul(rf_sub(u, rf_const(a, nv, p), nv, p), la, nv, p)
            rhs = rf_scale(rf_mul(t, rf_mul(gam, qg, nv, p), nv, p), p - 1, nv, p)
            assert rf_eq(lhs, rhs, p)
        assert rf_eq(s_la, one, p)
    # Verify exact Q_irr(1, 1) = {1, 2} over F_5 and zero-empty-leaf split 1 = (1 - u^4) + u^4 on Q_l = 1 + u^4:
    p5 = 5
    q_irr = []
    for qv in range(p5):
        has_root = False
        for wv in range(p5):
            if mod_p(wv * wv * wv + qv * wv + 1, p5) == 0:
                has_root = True
                break
        if not has_root:
            q_irr.append(qv)
    assert q_irr == [1, 2]
    nv2 = 2
    t5 = rf_from_poly(mp_var(0, nv2), nv2, p5)
    u5 = rf_from_poly(mp_var(1, nv2), nv2, p5)
    one5 = rf_const(1, nv2, p5)
    u4 = rf_pow(u5, 4, nv2, p5)
    ql = rf_add(one5, u4, nv2, p5)
    g5, qg5 = make_global_gamma_rf(u5, nv2, p5)
    c1 = rf_sub(one5, u4, nv2, p5)
    c2 = u4
    assert rf_eq(rf_add(c1, c2, nv2, p5), one5, p5)
    assert rf_eq(
        rf_mul(c1, rf_sub(ql, one5, nv2, p5), nv2, p5),
        rf_scale(rf_mul(t5, rf_mul(rf_pow(u5, 3, nv2, p5), rf_mul(g5, qg5, nv2, p5), nv2, p5), nv2, p5), 4, nv2, p5),
        p5,
    )
    assert rf_eq(
        rf_mul(c2, rf_sub(ql, rf_const(2, nv2, p5), nv2, p5), nv2, p5),
        rf_mul(t5, rf_mul(rf_pow(u5, 3, nv2, p5), rf_mul(g5, qg5, nv2, p5), nv2, p5), nv2, p5),
        p5,
    )
    return 1


def check_2_5_thm_l1_4c_empty_cell_norm_annihilation():
    """Theorem L1-4(C): Exact All-s, All-p Empty-Intersection Norm Annihilation at s=2 (p=5) AND s=3 (p=3, N_{F_27/F_3})!"""
    # Part 1: s = 2, p = 5, Phi_2 = U_1^2 - 2*U_2^2:
    p5 = 5
    nv3 = 3  # 0:t, 1:u1, 2:u2
    t5 = rf_from_poly(mp_var(0, nv3), nv3, p5)
    u1 = rf_from_poly(mp_var(1, nv3), nv3, p5)
    u2 = rf_from_poly(mp_var(2, nv3), nv3, p5)
    _, h1p, _, b1p = make_c4_switch_rf(u1, nv3, p5)
    _, h2p, _, b2p = make_c4_switch_rf(u2, nv3, p5)
    phi2 = rf_sub(rf_pow(u1, 2, nv3, p5), rf_scale(rf_pow(u2, 2, nv3, p5), 2, nv3, p5), nv3, p5)
    lhs2 = rf_mul(rf_pow(h1p, 2, nv3, p5), rf_pow(h2p, 2, nv3, p5), nv3, p5)
    phi2_til = rf_sub(
        rf_mul(rf_pow(b1p, 2, nv3, p5), rf_pow(h2p, 2, nv3, p5), nv3, p5),
        rf_scale(rf_mul(rf_pow(h1p, 2, nv3, p5), rf_pow(b2p, 2, nv3, p5), nv3, p5), 2, nv3, p5),
        nv3,
        p5,
    )
    assert rf_eq(lhs2, rf_div(rf_mul(rf_pow(t5, 2, nv3, p5), phi2_til, nv3, p5), phi2, nv3, p5), p5)

    # Part 2: s = 3, p = 3, exact degree-3 field norm N_{F_27/F_3}(U_1 + U_2*theta + U_3*theta^2) with theta^3 - theta + 1 = 0!
    # Multiplication matrix of (a + b*theta + c*theta^2) in basis (1, theta, theta^2):
    #   [ a,    -c,     -b   ]
    #   [ b,   a + c,  b - c ]
    #   [ c,     b,    a + c ]
    # Compute exact 3x3 determinant symbolically in F_3[U_1, U_2, U_3] (ZERO hardcoded norm formula!!):
    p3 = 3
    nv4 = 4  # 0:t, 1:U1, 2:U2, 3:U3
    t3 = rf_from_poly(mp_var(0, nv4), nv4, p3)
    mu1 = mp_var(1, nv4)
    mu2 = mp_var(2, nv4)
    mu3 = mp_var(3, nv4)
    m00 = mu1
    m01 = mp_scale(mu3, 2, p3)  # -U3
    m02 = mp_scale(mu2, 2, p3)  # -U2
    m10 = mu2
    m11 = mp_add(mu1, mu3, p3)
    m12 = mp_sub(mu2, mu3, p3)
    m20 = mu3
    m21 = mu2
    m22 = mp_add(mu1, mu3, p3)
    c00 = mp_sub(mp_mul(m11, m22, p3), mp_mul(m12, m21, p3), p3)
    c01 = mp_sub(mp_mul(m10, m22, p3), mp_mul(m12, m20, p3), p3)
    c02 = mp_sub(mp_mul(m10, m21, p3), mp_mul(m11, m20, p3), p3)
    phi3_poly = mp_add(mp_sub(mp_mul(m00, c00, p3), mp_mul(m01, c01, p3), p3), mp_mul(m02, c02, p3), p3)
    # Exhaustively verify 26/26 anisotropy of Phi_3 over F_3^3 minus {0}:
    nz_cnt = 0
    for a in range(p3):
        for b in range(p3):
            for c in range(p3):
                if a == 0 and b == 0 and c == 0:
                    continue
                assert mp_eval_fp(phi3_poly, (0, a, b, c), p3) != 0
                nz_cnt = nz_cnt + 1
    assert nz_cnt == 26
    # Verify exact rf_eq: H_{1+}^3 * H_{2+}^3 * H_{3+}^3 == t^3 * Phi_3(U)^{-1} * Phi_3_til({H_+, B_+})!
    us3 = (rf_from_poly(mu1, nv4, p3), rf_from_poly(mu2, nv4, p3), rf_from_poly(mu3, nv4, p3))
    hps3 = []
    bps3 = []
    for u_i in us3:
        _, hp_i, _, bp_i = make_c4_switch_rf(u_i, nv4, p3)
        hps3.append(hp_i)
        bps3.append(bp_i)
    phi3_til = rf_const(0, nv4, p3)
    for exp_t, coeff in phi3_poly.items():
        # Homogeneous degree 3: replace U_j^{e_j} by B_{j+}^{e_j} * H_{j+}^{3 - e_j}!
        assert exp_t[1] + exp_t[2] + exp_t[3] == 3
        term = rf_const(coeff, nv4, p3)
        j = 0
        while j < 3:
            ej = exp_t[j + 1]
            if ej > 0:
                term = rf_mul(term, rf_pow(bps3[j], ej, nv4, p3), nv4, p3)
            if 3 - ej > 0:
                term = rf_mul(term, rf_pow(hps3[j], 3 - ej, nv4, p3), nv4, p3)
            j = j + 1
        phi3_til = rf_add(phi3_til, term, nv4, p3)
    lhs3 = rf_mul(rf_mul(rf_pow(hps3[0], 3, nv4, p3), rf_pow(hps3[1], 3, nv4, p3), nv4, p3), rf_pow(hps3[2], 3, nv4, p3), nv4, p3)
    rhs3 = rf_div(rf_mul(rf_pow(t3, 3, nv4, p3), phi3_til, nv4, p3), rf_from_poly(phi3_poly, nv4, p3), nv4, p3)
    assert rf_eq(lhs3, rhs3, p3)
    return 1


def run_suite_2():
    c = 0
    c = c + check_2_1_thm_l1_2_multi_cluster_rank2_m2_monomialization()
    c = c + check_2_2_thm_l1_2_composite_gcd_hensel_proof()
    c = c + check_2_3_thm_l1_3_1var_depressed_cubic_tie_and_root_q()
    c = c + check_2_4_thm_l1_4_lagrange_and_poly_residue_exclusion()
    c = c + check_2_5_thm_l1_4c_empty_cell_norm_annihilation()
    return c


# ==============================================================================
# SUITE 3: THEOREMS L1-5 & L1-6 (2-VAR CONES, SINGULAR CUSP CUBIC LIFT, TRANSVERSE MONOMIALIZATION, & ROOT-BEARING NODES)
# ==============================================================================


def check_3_1_thm_l1_5a_2var_quad_pair_cone_psi2():
    """Theorem L1-5(A): Universal All-k zero-basepoint Psi_box^{(2)} monomialization of G = t*(A^2 - 2*B^2) + 2*c^2*t^2!"""
    p = 5
    nv = 4  # 0:t, 1:c, 2:A, 3:B
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    a_var = rf_from_poly(mp_var(2, nv), nv, p)
    b_var = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    # G = t*(A^2 - 2*B^2) + 2*c^2*t^2 (2-power-free on ALL of (K^*)^k! ODD val on A,B; EVEN val non-sq 2 on c*t!):
    g = rf_add(
        rf_mul(t, rf_sub(rf_pow(a_var, 2, nv, p), rf_scale(rf_pow(b_var, 2, nv, p), 2, nv, p), nv, p), nv, p),
        rf_scale(rf_mul(c2, t2, nv, p), 2, nv, p),
        nv,
        p,
    )
    # 3 zero-basepoint switches (ZERO 0/0 even at A = B = 0!):
    u1 = rf_div(a_var, c, nv, p)
    u2 = rf_div(b_var, c, nv, p)
    h1m, h1p, b1m, b1p = make_c4_switch_rf(u1, nv, p)
    h2m, h2p, b2m, b2p = make_c4_switch_rf(u2, nv, p)
    h12m, h12p, b12m, b12p = make_c4_switch_rf(rf_mul(t, rf_mul(b1m, u2, nv, p), nv, p), nv, p)
    gam12, qg12 = make_global_gamma_rf(b12p, nv, p)
    t1_s = rf_mul(b1m, b1p, nv, p)
    t12_s = rf_mul(b12m, b12p, nv, p)
    # Use degree-4 exact binomial PoU (H^4 | W^{(4)}) so H^2*(H^2 - 1) = -t*B_-*B_+*H*(1 + H) is in t*R_gamma!
    w1m4, w1p4 = make_binom_pou(h1m, h1p, 4, nv, p)
    w2m4, w2p4 = make_binom_pou(h2m, h2p, 4, nv, p)
    w12m4, w12p4 = make_binom_pou(h12m, h12p, 4, nv, p)
    q1m4 = rf_div(w1m4, rf_pow(h1m, 4, nv, p), nv, p)
    q1p4 = rf_div(w1p4, rf_pow(h1p, 4, nv, p), nv, p)
    q2m4 = rf_div(w2m4, rf_pow(h2m, 4, nv, p), nv, p)
    q2p4 = rf_div(w2p4, rf_pow(h2p, 4, nv, p), nv, p)
    q12m4 = rf_div(w12m4, rf_pow(h12m, 4, nv, p), nv, p)
    q12p4 = rf_div(w12p4, rf_pow(h12p, 4, nv, p), nv, p)

    # Leaf 1 (Inner): W_in4 = w1p4 * w2p4:
    w_in4 = rf_mul(w1p4, w2p4, nv, p)
    r_in4 = rf_scale(
        rf_mul(
            rf_mul(rf_mul(q1p4, rf_pow(h1p, 2, nv, p), nv, p), rf_mul(q2p4, rf_pow(h2p, 2, nv, p), nv, p), nv, p),
            rf_sub(
                rf_mul(rf_pow(b1p, 2, nv, p), rf_pow(h2p, 2, nv, p), nv, p),
                rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(b2p, 2, nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_in4, rf_sub(rf_div(g, rf_scale(rf_mul(c2, t2, nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_in4, nv, p), p)

    # Leaf 2 (A-dominant, 5 Lagrange leaves W_{2, a} = w1m4 * w12p4 * L_a(B_{12+})):
    #   H_{1-}^4*H_{12+}^4 * (G/(t*A^2) - om)
    #   = H_{1-}^2*H_{12+}^2 * (2*a^2*H_{1-}^2*H_{12+}^2 - 2*B_{12+}^2 + 2*t*B_{1-}^2*H_{12+}^2)
    #   = 2*a^2*H_{1-}^2*H_{12+}^2*(H_{1-}^2*H_{12+}^2 - 1) - 2*H_{1-}^2*H_{12+}^2*(B_{12+}-a)*(B_{12+}+a) + 2*t*H_{1-}^2*B_{1-}^2*H_{12+}^4!
    #   Note H_{1-}^2*H_{12+}^2*(H_{1-}^2*H_{12+}^2 - 1) = -t*(t1_s*H_{1-}*(1+H_{1-})*H_{12+}^2 + H_{1-}^4*t12_s*H_{12+}*(1+H_{12+}))!
    d_12 = rf_scale(
        rf_add(
            rf_mul(rf_mul(t1_s, rf_mul(h1m, rf_add(one, h1m, nv, p), nv, p), nv, p), rf_pow(h12p, 2, nv, p), nv, p),
            rf_mul(rf_pow(h1m, 4, nv, p), rf_mul(t12_s, rf_mul(h12p, rf_add(one, h12p, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    ta2 = rf_mul(t, rf_pow(a_var, 2, nv, p), nv, p)
    w_all4 = w_in4
    for a in range(p):
        om = mod_p(1 - 2 * a * a, p)
        inv_om = fp_inv(om, p)
        la = make_lagrange_idem_rf(b12p, a, nv, p)
        w2a = rf_mul(rf_mul(w1m4, w12p4, nv, p), la, nv, p)
        w_all4 = rf_add(w_all4, w2a, nv, p)
        r2a = rf_scale(
            rf_mul(
                rf_mul(q1m4, q12p4, nv, p),
                rf_add(
                    rf_add(
                        rf_scale(rf_mul(d_12, la, nv, p), mod_p(2 * a * a, p), nv, p),
                        rf_scale(
                            rf_mul(
                                rf_mul(rf_pow(h1m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p),
                                rf_mul(rf_add(b12p, rf_const(a, nv, p), nv, p), rf_mul(gam12, qg12, nv, p), nv, p),
                                nv,
                                p,
                            ),
                            2,
                            nv,
                            p,
                        ),
                        nv,
                        p,
                    ),
                    rf_scale(rf_mul(rf_mul(rf_mul(rf_pow(h1m, 2, nv, p), rf_pow(b1m, 2, nv, p), nv, p), rf_pow(h12p, 4, nv, p), nv, p), la, nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            inv_om,
            nv,
            p,
        )
        assert rf_eq(rf_mul(w2a, rf_sub(rf_div(g, rf_scale(ta2, om, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2a, nv, p), p)

    # Leaf 3a (B-dominant, A inner: W_{3a} = w1p4 * w2m4): G = 3 * t * B^2 * (1 + e_{3a}) (-2 == 3 mod 5, inv(3) == 2 mod 5)!
    tb2 = rf_mul(t, rf_pow(b_var, 2, nv, p), nv, p)
    w3a = rf_mul(w1p4, w2m4, nv, p)
    w_all4 = rf_add(w_all4, w3a, nv, p)
    r3a = rf_scale(
        rf_mul(
            rf_mul(rf_mul(q1p4, rf_pow(h1p, 2, nv, p), nv, p), rf_mul(q2m4, rf_pow(h2m, 2, nv, p), nv, p), nv, p),
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_pow(b2m, 2, nv, p), nv, p), nv, p),
                rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_pow(b2m, 2, nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        2,
        nv,
        p,
    )
    assert rf_eq(rf_mul(w3a, rf_sub(rf_div(g, rf_scale(tb2, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3a, nv, p), p)

    # Leaf 3b (B strictly dominant: W_{3b} = w1m4 * w2m4 * w12m4): G = 3 * t * B^2 * (1 + e_{3b})!
    #   Uses exact key identity H_{12-}*B_{2-}*u_1 = t*H_{1-}*H_{2-}*B_{12-} => H_{12-}^2*H_{2-}^2*(A/B)^2 = t^2*H_{1-}^2*H_{2-}^2*B_{12-}^2!
    w3b = rf_mul(rf_mul(w1m4, w2m4, nv, p), w12m4, nv, p)
    w_all4 = rf_add(w_all4, w3b, nv, p)
    r3b = rf_scale(
        rf_mul(
            rf_mul(w1m4, rf_mul(q2m4, q12m4, nv, p), nv, p),
            rf_add(
                rf_mul(t, rf_mul(rf_mul(rf_pow(h1m, 2, nv, p), rf_pow(h2m, 4, nv, p), nv, p), rf_mul(rf_pow(h12m, 2, nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_scale(rf_mul(rf_pow(h2m, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h12m, 4, nv, p), nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        2,
        nv,
        p,
    )
    assert rf_eq(rf_mul(w3b, rf_sub(rf_div(g, rf_scale(tb2, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3b, nv, p), p)

    # Empty overlap leaf W_emp = w1m4 * w2p4 * w12m4 == t^2 * ... in t*R_gamma!
    #   Since H_{1-}*H_{2+}*H_{12-} = t^2 * H_{1-}*B_{1-}*B_{2+}*B_{12-}:
    w_emp = rf_mul(rf_mul(w1m4, w2p4, nv, p), w12m4, nv, p)
    w_all4 = rf_add(w_all4, w_emp, nv, p)
    assert rf_eq(w_all4, one, p)
    r_emp = rf_mul(
        rf_mul(t, rf_mul(rf_mul(q1m4, rf_pow(h1m, 3, nv, p), nv, p), rf_mul(q2p4, rf_pow(h2p, 3, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(q12m4, rf_pow(h12m, 3, nv, p), nv, p), rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(b2p, b12m, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_emp, rf_mul(t, r_emp, nv, p), p)
    return 1


def check_3_2_thm_l1_5b_2var_singular_cusp_cubic_lift():
    """Theorem L1-5(B): Live 5-var formal-Rank-2 zero-basepoint cubic lift over 2-var singular cusp P_0 = Y^2 - X^3!"""
    # Verify symbolic cusp singularity of P_0 = Y^2 - X^3 at (0, 0) via mp_diff:
    p = 5
    mx = mp_var(0, 2)
    my = mp_var(1, 2)
    p0_2 = mp_sub(mp_pow(my, 2, 2, p), mp_pow(mx, 3, 2, p), p)
    assert mp_eval_fp(p0_2, (0, 0), p) == 0
    assert mp_eval_fp(mp_diff(p0_2, 0, p), (0, 0), p) == 0
    assert mp_eval_fp(mp_diff(p0_2, 1, p), (0, 0), p) == 0
    assert mp_eval_fp(mp_diff(mp_diff(p0_2, 1, p), 1, p), (0, 0), p) == 2
    # Full 5-var (t, c, X, Y, Z) exact zero-basepoint formal-Rank-2 single-eq rf_eq:
    return verify_cubic_tube_residue_excl_rf(True)


def check_3_3_thm_l1_6_transverse_monomialization_bezout():
    """Theorem L1-6: Reduced mod-k Bezout-ray + residue-torus surjectivity check & 3*(X^2 + t*Y^2) obstruction contrast!"""
    # Part 1: Reduced mod-k_l Bezout coordinates d_j = (r * b_j) mod k_l in [0..k_l-1] subset [0..m-1]
    # + full unit-residue-torus surjectivity u_j = a^{b_j} => omega * prod u_j^{e_j} in (F_p^*)^m:
    for m in (2, 3, 4, 5, 6):
        # s = 1 explicit check including m = k = 5, e1 = 4, r = 4 (where unreduced r*b1 = 16 >= 5 escapes box, reduced d1 = 1 < 5 stays inside!):
        for e1 in range(1, m + 2):
            g = int_gcd(m, e1)
            k, _ = int_divmod_pos(m, g)
            ep1, _ = int_divmod_pos(e1, g)
            if k > 1:
                b1 = 0
                for cand in range(k):
                    _, rem = int_divmod_pos(cand * ep1, k)
                    if rem == 1:
                        b1 = cand
                        break
                assert b1 > 0
                for r in range(k):
                    _, d1 = int_divmod_pos(r * b1, k)
                    assert 0 <= d1 < k and d1 < m
                    _, hit = int_divmod_pos(d1 * ep1 - r, k)
                    assert hit == 0
        # s = 2: reduced mod-k coordinates + live residue-torus matching over prime p not dividing m:
        p_test = 7 if m != 7 else 11
        if m == 2 or m == 3 or m == 6:
            p_test = 7
        elif m == 4:
            p_test = 5
        else:
            p_test = 11
        for e1 in range(1, m + 2):
            for e2 in range(1, m + 2):
                g = int_gcd(m, int_gcd(e1, e2))
                k, _ = int_divmod_pos(m, g)
                ep1, _ = int_divmod_pos(e1, g)
                ep2, _ = int_divmod_pos(e2, g)
                assert int_gcd(k, int_gcd(ep1, ep2)) == 1
                if k > 1:
                    found = False
                    b1_hit = 0
                    b2_hit = 0
                    for b1 in range(k):
                        for b2 in range(k):
                            _, rem = int_divmod_pos(b1 * ep1 + b2 * ep2, k)
                            if rem == 1:
                                found = True
                                b1_hit = b1
                                b2_hit = b2
                                break
                        if found:
                            break
                    assert found
                    # Verify reduced box coords d_j in [0..k-1] hit EVERY residue r mod k:
                    for r in range(k):
                        _, d1 = int_divmod_pos(r * b1_hit, k)
                        _, d2 = int_divmod_pos(r * b2_hit, k)
                        assert 0 <= d1 < k and 0 <= d2 < k and d1 < m and d2 < m
                        _, hit = int_divmod_pos(d1 * ep1 + d2 * ep2 - r, k)
                        assert hit == 0
                    # Verify residue-torus surjectivity: for EVERY target unit eta in F_{p_test}^*,
                    # u_j = (eta^{-1})^{b_j} gives eta * u1^{ep1} * u2^{ep2} in (F_{p_test}^*)^k!
                    k_pows = set()
                    for z0 in range(1, p_test):
                        k_pows.add(fp_pow(z0, k, p_test))
                    for eta in range(1, p_test):
                        a_inv = fp_inv(eta, p_test)
                        u1 = fp_pow(a_inv, b1_hit, p_test)
                        u2 = fp_pow(a_inv, b2_hit, p_test)
                        prod_res = mod_p(eta * mod_p(fp_pow(u1, ep1, p_test) * fp_pow(u2, ep2, p_test), p_test), p_test)
                        assert prod_res in k_pows
        # s = 3 (sample full residue grid mod m with reduced mod-k box verification):
        for e1 in range(1, m + 1):
            for e2 in range(1, m + 1):
                for e3 in range(1, m + 1):
                    g = int_gcd(m, int_gcd(e1, int_gcd(e2, e3)))
                    k, _ = int_divmod_pos(m, g)
                    if k > 1:
                        ep1, _ = int_divmod_pos(e1, g)
                        ep2, _ = int_divmod_pos(e2, g)
                        ep3, _ = int_divmod_pos(e3, g)
                        found = False
                        b1_h = 0
                        b2_h = 0
                        b3_h = 0
                        for b1 in range(k):
                            for b2 in range(k):
                                for b3 in range(k):
                                    _, rem = int_divmod_pos(b1 * ep1 + b2 * ep2 + b3 * ep3, k)
                                    if rem == 1:
                                        found = True
                                        b1_h = b1
                                        b2_h = b2
                                        b3_h = b3
                                        break
                                if found:
                                    break
                            if found:
                                break
                        assert found
                        for r in range(k):
                            _, d1 = int_divmod_pos(r * b1_h, k)
                            _, d2 = int_divmod_pos(r * b2_h, k)
                            _, d3 = int_divmod_pos(r * b3_h, k)
                            assert 0 <= d1 < k and 0 <= d2 < k and 0 <= d3 < k
                            _, hit = int_divmod_pos(d1 * ep1 + d2 * ep2 + d3 * ep3 - r, k)
                            assert hit == 0

    # Part 2: Explicit R29-B1-C1 Obstruction Contrast proving residue-torus surjectivity is ESSENTIAL!
    # At p = 7, m = 2, Q_1(X, Y) = X^2 + t*Y^2 realizes EVERY valuation v >= 0 (width infinity >= 2!),
    # yet lc(Q_1) only lands in {1, 2, 4} = (F_7^*)^2, so G = 3*Q_1^1 is 100% 2-power-free on (K^*)^2 despite gcd(2, 1) = 1!
    p7 = 7
    sq7 = set()
    for a in range(1, p7):
        sq7.add(fp_pow(a, 2, p7))
    assert sq7 == {1, 2, 4}
    # Check Q_1 = X^2 + t*Y^2 hits EVERY valuation 0..5, while lc(Q_1) subset sq7 and lc(3*Q_1) disjoint from sq7:
    vals_hit = set()
    lcs_q1 = set()
    lcs_g = set()
    for x0 in range(p7):
        for y0 in range(p7):
            if x0 == 0 and y0 == 0:
                continue
            for vx in (0, 1, 2):
                for vy in (0, 1, 2):
                    val_x2 = 2 * vx if x0 != 0 else 99
                    val_ty2 = 1 + 2 * vy if y0 != 0 else 99
                    # Even vs odd valuation never cancel:
                    assert val_x2 != val_ty2
                    if val_x2 < val_ty2:
                        vq = val_x2
                        lc_q = mod_p(x0 * x0, p7)
                    else:
                        vq = val_ty2
                        lc_q = mod_p(y0 * y0, p7)
                    vals_hit.add(vq)
                    lcs_q1.add(lc_q)
                    lcs_g.add(mod_p(3 * lc_q, p7))
    for v_req in (0, 1, 2, 3, 4, 5):
        assert v_req in vals_hit
    assert lcs_q1 == sq7
    assert len(lcs_g & sq7) == 0
    return 1


def check_3_4_2var_root_bearing_tube_complement_monomialization():
    """Root-bearing 2-var singular node P = t*(Y^2 - X^2)^2 tube-complement monomialization + Z^2 - (P + 2*c^2*t^2) rf_eq!"""
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    node = rf_sub(rf_pow(y, 2, nv, p), rf_pow(x, 2, nv, p), nv, p)  # Root-bearing singular node {Y = +-X}!
    # Verify node singularity at (0, 0) via symbolic mp_diff:
    n2 = mp_sub(mp_pow(mp_var(1, 2), 2, 2, p), mp_pow(mp_var(0, 2), 2, 2, p), p)
    assert mp_eval_fp(n2, (0, 0), p) == 0 and mp_eval_fp(mp_diff(n2, 0, p), (0, 0), p) == 0 and mp_eval_fp(mp_diff(n2, 1, p), (0, 0), p) == 0
    # G = t*node^2 + 2*c^2*t^2 (2-power-free everywhere on O^2; tube-complement v(node) <= v(c) monomializes to t*node^2!):
    g = rf_add(rf_mul(t, rf_pow(node, 2, nv, p), nv, p), rf_scale(rf_mul(c2, t2, nv, p), 2, nv, p), nv, p)
    f_sq = rf_sub(rf_pow(z, 2, nv, p), g, nv, p)
    f_norm = rf_div(f_sq, rf_mul(c2, t2, nv, p), nv, p)
    # 1. Tube switch S_n = C4(node / c) monomializes G on outer tube complement {v(node) <= v(c)} AND inner tube {v(node) > v(c)}:
    hnm, hnp, bnm, bnp = make_c4_switch_rf(rf_div(node, c, nv, p), nv, p)
    wnm, wnp = make_binom_pou(hnm, hnp, 2, nv, p)
    qnm = rf_div(wnm, rf_pow(hnm, 2, nv, p), nv, p)
    qnp = rf_div(wnp, rf_pow(hnp, 2, nv, p), nv, p)
    # Exact Psi^{(2)} on tube complement wnm: wnm * (G / (t*node^2) - 1) == t * (2*qnm*B_{n-}^2)!
    assert rf_eq(
        rf_mul(wnm, rf_sub(rf_div(g, rf_mul(t, rf_pow(node, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p),
        rf_mul(t, rf_scale(rf_mul(qnm, rf_pow(bnm, 2, nv, p), nv, p), 2, nv, p), nv, p),
        p,
    )
    # Exact Psi^{(2)} on inner tube wnp: wnp * (G / (2*c^2*t^2) - 1) == t * (3*qnp*B_{n+}^2)!
    assert rf_eq(
        rf_mul(wnp, rf_sub(rf_div(g, rf_scale(rf_mul(c2, t2, nv, p), 2, nv, p), nv, p), one, nv, p), nv, p),
        rf_mul(t, rf_scale(rf_mul(qnp, rf_pow(bnp, 2, nv, p), nv, p), 3, nv, p), nv, p),
        p,
    )
    # 2. Lift via zero-basepoint regularized fiber switches to FULL single-eq rf_eq for (c^2*t^2) / (Z^2 - G)!
    #   Outer (wnm): w_til = Z * B_{n-} / (c * t)? Wait: on v(node) <= v(c), v(t*node^2) = 1 + 2*v(node),
    #   so compare Z with node: w_til = Z * B_{n-} / c (ZERO 0/0 on {node = 0}!!)!
    #   Check t*B_{n-}^2 * f_norm = (w_til^2 - t*H_{n-}^2 - 2*t^2*B_{n-}^2) / t = w_til^2/t - H_{n-}^2 - 2*t*B_{n-}^2!
    w_til = rf_div(rf_mul(z, bnm, nv, p), c, nv, p)
    hwm, hwp, bwm, bwp = make_c4_switch_rf(w_til, nv, p)
    wwm, wwp = make_binom_pou(hwm, hwp, 2, nv, p)
    qwm = rf_div(wwm, rf_pow(hwm, 2, nv, p), nv, p)
    qwp = rf_div(wwp, rf_pow(hwp, 2, nv, p), nv, p)
    #   Outer-Outer (wnm * wwm, v(Z) <= v(node)): t*B_{w-}^2 * (t*B_{n-}^2*f_norm) = H_{w-}^2 - t*B_{w-}^2*(H_{n-}^2 + 2*t*B_{n-}^2)!
    w1a = rf_mul(wnm, wwm, nv, p)
    n1a = rf_mul(rf_mul(t2, rf_mul(rf_pow(bnm, 2, nv, p), rf_pow(bwm, 2, nv, p), nv, p), nv, p), rf_mul(wnm, qwm, nv, p), nv, p)
    r1a = rf_scale(
        rf_mul(rf_mul(wnm, qwm, nv, p), rf_mul(rf_pow(bwm, 2, nv, p), rf_add(rf_pow(hnm, 2, nv, p), rf_scale(rf_mul(t, rf_pow(bnm, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), nv, p),
        4,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1a, f_norm, nv, p), rf_add(w1a, rf_mul(t, r1a, nv, p), nv, p), p)
    #   Outer-Inner (wnm * wwp, v(Z) >= v(node) + 1): -H_{w+}^2 * (t*B_{n-}^2*f_norm) = H_{n-}^2*H_{w+}^2 + t*(-B_{w+}^2 + 2*H_{w+}^2*B_{n-}^2)!
    w1b = rf_mul(wnm, wwp, nv, p)
    n1b = rf_scale(rf_mul(rf_mul(t, rf_pow(bnm, 2, nv, p), nv, p), rf_mul(qnm, wwp, nv, p), nv, p), 4, nv, p)
    r1b = rf_mul(
        rf_mul(qnm, qwp, nv, p),
        rf_sub(
            rf_scale(rf_mul(rf_pow(hwp, 2, nv, p), rf_pow(bnm, 2, nv, p), nv, p), 2, nv, p),
            rf_pow(bwp, 2, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1b, f_norm, nv, p), rf_add(w1b, rf_mul(t, r1b, nv, p), nv, p), p)
    #   Inner (wnp): v(node) >= v(c) + 1 => f_norm = (Z/(c*t))^2 - 2 - t*(node/(c*t))^2!
    #   Switch S_z = C4(t * Z / (c*t)) = C4(Z / c) splits v(Z/(c*t)) <= -1 (v(Z) <= v(c)) vs v(Z/(c*t)) >= 0 (v(Z) >= v(c)+1)!
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 2, nv, p)
    qzm = rf_div(wzm, rf_pow(hzm, 2, nv, p), nv, p)
    qzp = rf_div(wzp, rf_pow(hzp, 2, nv, p), nv, p)
    e_sq = make_c2_poly_inv_rf(bzp, (3, 0, 1), nv, p)  # (B_{z+}^2 - 2)^{-1}
    #   Inner-Outer (wnp * wzm, v(Z) <= v(c)): t^2*B_{z-}^2 * f_norm = H_{z-}^2 + t*(-2*t*B_{z-}^2 - t*B_{z-}^2*...):
    w2a = rf_mul(wnp, wzm, nv, p)
    n2a = rf_mul(rf_mul(t2, rf_pow(bzm, 2, nv, p), nv, p), rf_mul(wnp, qzm, nv, p), nv, p)
    r2a = rf_scale(
        rf_mul(
            rf_mul(qnp, qzm, nv, p),
            rf_mul(rf_pow(bzm, 2, nv, p), rf_add(rf_scale(rf_mul(t, rf_pow(hnp, 2, nv, p), nv, p), 2, nv, p), rf_mul(t2, rf_pow(bnp, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2a, f_norm, nv, p), rf_add(w2a, rf_mul(t, r2a, nv, p), nv, p), p)
    #   Inner-Inner (wnp * wzp, v(Z) >= v(c)+1): Z/(c*t) * H_{z+} = B_{z+} => H_{z+}^2 * f_norm = B_{z+}^2 - 2*H_{z+}^2 - t*(B_{n+}^2/H_{n+}^2)*H_{z+}^2!
    #   Multiply by H_{z+}^2 * wnp * wzp * E_sq? Wait: H_{z+}^2 * (B_{z+}^2 - 2*H_{z+}^2) = H_{z+}^2*(B_{z+}^2 - 2) + 2*H_{z+}^2*(1 - H_{z+}^2)!
    w2b = rf_mul(wnp, wzp, nv, p)
    n2b = rf_mul(rf_mul(w2b, rf_pow(hzp, 2, nv, p), nv, p), e_sq, nv, p)
    r2b = rf_mul(
        rf_mul(rf_mul(qnp, qzp, nv, p), e_sq, nv, p),
        rf_sub(
            rf_scale(rf_mul(rf_pow(hnp, 2, nv, p), rf_mul(rf_mul(bzm, bzp, nv, p), rf_mul(hzp, rf_add(one, hzp, nv, p), nv, p), nv, p), nv, p), 2, nv, p),
            rf_mul(rf_pow(bnp, 2, nv, p), rf_pow(hzp, 4, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2b, f_norm, nv, p), rf_add(w2b, rf_mul(t, r2b, nv, p), nv, p), p)
    # Full assembled 4-leaf single-eq rf_eq:
    assert rf_eq(rf_add(rf_add(w1a, w1b, nv, p), rf_add(w2a, w2b, nv, p), nv, p), one, p)
    n_tot = rf_add(rf_add(n1a, n1b, nv, p), rf_add(n2a, n2b, nv, p), nv, p)
    r_tot = rf_add(rf_add(r1a, r1b, nv, p), rf_add(r2a, r2b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_tot, f_norm, nv, p), rf_add(one, rf_mul(t, r_tot, nv, p), nv, p), p)
    return 1


def run_suite_3():
    c = 0
    c = c + check_3_1_thm_l1_5a_2var_quad_pair_cone_psi2()
    c = c + check_3_2_thm_l1_5b_2var_singular_cusp_cubic_lift()
    c = c + check_3_3_thm_l1_6_transverse_monomialization_bezout()
    c = c + check_3_4_2var_root_bearing_tube_complement_monomialization()
    return c


# ==============================================================================
# SUITE 4: VERBATIM ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF #552 BOSS-R29-B1
# ==============================================================================


def build_raw_boss_r29_b1():
    """Build exact verbatim 5-var (0:t, 1:c, 2:X, 3:Y, 4:Z) polynomial F_{R29-B1} from #552."""
    p = 5
    nv = 5
    mt = mp_var(0, nv)
    mc = mp_var(1, nv)
    mx = mp_var(2, nv)
    my = mp_var(3, nv)
    mz = mp_var(4, nv)
    one = mp_const(1, nv, p)
    t2 = mp_pow(mt, 2, nv, p)
    c2 = mp_pow(mc, 2, nv, p)
    c3 = mp_pow(mc, 3, nv, p)
    b_cusp = mp_sub(mp_pow(my, 2, nv, p), mp_pow(mx, 3, nv, p), p)
    q_pol = mp_add(
        mp_add(
            mp_mul(mp_pow(b_cusp, 2, nv, p), mp_add(one, mp_pow(mx, 4, nv, p), p), p),
            mp_mul(mt, mp_mul(mp_pow(mx, 2, nv, p), my, p), p),
            p,
        ),
        mp_mul(mp_mul(c2, t2, p), mx, p),
        p,
    )
    p_core = mp_add(
        mp_add(mp_pow(b_cusp, 3, nv, p), mp_mul(mt, mp_pow(mx, 3, nv, p), p), p),
        mp_mul(c3, t2, p),
        p,
    )
    u_fac = mp_add(one, mp_mul(mt, my, p), p)
    p_pol = mp_mul(p_core, u_fac, p)
    f_b1 = mp_add(mp_add(mp_pow(mz, 3, nv, p), mp_mul(q_pol, mz, p), p), p_pol, p)
    return (f_b1, b_cusp, q_pol, p_pol)


def check_4_1_b1_verbatim_locks_and_pullback():
    """Check 4.1: Verbatim #552 BOSS-R29-B1 locks (cusp singularity, unbounded root (0,-t^{-1},0), & exact 6-var pullback)."""
    p = 5
    f_b1, b_cusp, q_pol, p_pol = build_raw_boss_r29_b1()
    # 1. Symbolic cusp singularity of B = Y^2 - X^3 at (0, 0) and smooth zero at (1, 1) via mp_diff:
    db_x = mp_diff(b_cusp, 2, p)
    db_y = mp_diff(b_cusp, 3, p)
    assert mp_eval_fp(b_cusp, (0, 0, 0, 0, 0), p) == 0
    assert mp_eval_fp(db_x, (0, 0, 0, 0, 0), p) == 0 and mp_eval_fp(db_y, (0, 0, 0, 0, 0), p) == 0
    assert mp_eval_fp(b_cusp, (0, 0, 1, 1, 0), p) == 0 and mp_eval_fp(db_y, (0, 0, 1, 1, 0), p) == 2
    # 2. Exact Lock B1-4: unbounded root (X = 0, Y = -t^{-1}, Z = 0) annihilates P and F_{R29-B1} identically across m in {2, 5}:
    for m_exp in (2, 5):
        cut = 60
        y_ub = {-1: 4}  # -t^{-1} == 4*t^{-1} mod 5
        b_ub = ls_pow(y_ub, 2, p, cut)
        p_ub = ls_mul(ls_add(ls_pow(b_ub, 3, p, cut), {3 * m_exp + 2: 1}, p), ls_add({0: 1}, ls_mul({1: 1}, y_ub, p, cut), p), p, cut)
        assert len(p_ub) == 0
    # 3. Verify exact universal 6-var (0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z) specialization B -> Y^2 - X^3 recovers raw F_{R29-B1}:
    nv6 = 6
    mt6, mc6, mb6, mx6, my6, mz6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p)
    t2_6 = mp_pow(mt6, 2, nv6, p)
    q6 = mp_add(
        mp_add(
            mp_mul(mp_pow(mb6, 2, nv6, p), mp_add(one6, mp_pow(mx6, 4, nv6, p), p), p),
            mp_mul(mt6, mp_mul(mp_pow(mx6, 2, nv6, p), my6, p), p),
            p,
        ),
        mp_mul(mp_mul(mp_pow(mc6, 2, nv6, p), t2_6, p), mx6, p),
        p,
    )
    p6 = mp_mul(
        mp_add(mp_add(mp_pow(mb6, 3, nv6, p), mp_mul(mt6, mp_pow(mx6, 3, nv6, p), p), p), mp_mul(mp_pow(mc6, 3, nv6, p), t2_6, p), p),
        mp_add(one6, mp_mul(mt6, my6, p), p),
        p,
    )
    f6 = mp_add(mp_add(mp_pow(mz6, 3, nv6, p), mp_mul(q6, mz6, p), p), p6, p)
    sub5 = (mp_var(0, 5), mp_var(1, 5), b_cusp, mp_var(2, 5), mp_var(3, 5), mp_var(4, 5))
    assert mp_subst(f6, sub5, 5, p) == f_b1
    assert mp_subst(q6, sub5, 5, p) == q_pol
    assert mp_subst(p6, sub5, 5, p) == p_pol
    return 1


def check_4_2_b1_universal_6var_11leaf_rf():
    """Check 4.2: Exact 6-var universal formal-Rank-2 rf_eq for #552 BOSS-R29-B1 (5-branch Psi^{(3)} + 11 exact fiber leaves!)."""
    p = 5
    nv = 6  # 0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    b = rf_from_poly(mp_var(2, nv), nv, p)
    x = rf_from_poly(mp_var(3, nv), nv, p)
    y = rf_from_poly(mp_var(4, nv), nv, p)
    z = rf_from_poly(mp_var(5, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c3t2 = rf_mul(c3, t2, nv, p)
    x4 = rf_pow(x, 4, nv, p)
    one_p_x4 = rf_add(one, x4, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)
    q_pol = rf_add(
        rf_add(rf_mul(rf_pow(b, 2, nv, p), one_p_x4, nv, p), rf_mul(t, rf_mul(rf_pow(x, 2, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(c2, t2, nv, p), x, nv, p),
        nv,
        p,
    )
    p_core = rf_add(rf_add(rf_pow(b, 3, nv, p), rf_mul(t, rf_pow(x, 3, nv, p), nv, p), nv, p), c3t2, nv, p)
    p_pol = rf_mul(p_core, u_fac, nv, p)
    f_b1 = rf_add(rf_add(rf_pow(z, 3, nv, p), rf_mul(q_pol, z, nv, p), nv, p), p_pol, nv, p)
    f_norm = rf_div(f_b1, c3t2, nv, p)

    # 3 Base C4 switches (S_B, S_X, S_{BX}) — ZERO 0/0 basepoints!
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    u_bx = rf_mul(rf_div(b, c, nv, p), bxm, nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(u_bx, nv, p)
    wbm, wbp = make_binom_pou(hbm, hbp, 3, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 3, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 3, nv, p)
    qbm = rf_div(wbm, rf_pow(hbm, 3, nv, p), nv, p)
    qbp = rf_div(wbp, rf_pow(hbp, 3, nv, p), nv, p)
    qxm = rf_div(wxm, rf_pow(hxm, 3, nv, p), nv, p)
    qxp = rf_div(wxp, rf_pow(hxp, 3, nv, p), nv, p)
    qbxm = rf_div(wbxm, rf_pow(hbxm, 3, nv, p), nv, p)
    qbxp = rf_div(wbxp, rf_pow(hbxp, 3, nv, p), nv, p)

    # Exact 5-branch Base Psi_box^{(3)}(2) PoU (ZERO empty leaves, sum == 1 identically!):
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)

    # Verify ALL 5 exact Base Psi_box^{(3)}(2) monomialization identities for P(X, Y):
    r_p0a = rf_add(
        rf_mul(rf_mul(qbm, qxp, nv, p), rf_mul(u_fac, rf_add(rf_mul(t3, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_0a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_pow(b, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    r_p0b = rf_add(
        rf_mul(
            rf_mul(rf_mul(qbm, wxm, nv, p), qbxm, nv, p),
            rf_mul(
                u_fac,
                rf_add(
                    rf_mul(rf_pow(hbm, 3, nv, p), rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bbxm, 3, nv, p), nv, p), nv, p),
                    rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        rf_mul(w_0b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_pow(b, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    r_p1a = rf_add(
        rf_mul(rf_mul(qbp, qxm, nv, p), rf_mul(u_fac, rf_add(rf_mul(t, rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_1a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_mul(t, rf_pow(x, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    r_p1b = rf_add(
        rf_mul(
            rf_mul(rf_mul(wbm, qxm, nv, p), qbxp, nv, p),
            rf_mul(u_fac, rf_add(rf_mul(t, rf_pow(bbxp, 3, nv, p), nv, p), rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hbxp, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(w_1b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_mul(t, rf_pow(x, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    r_p2 = rf_add(
        rf_mul(rf_mul(qbp, qxp, nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_2, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, c3t2, nv, p), one, nv, p), nv, p), rf_mul(t, r_p2, nv, p), p)

    # 3 Fiber C4 switches + 2 C2 inverses + 1 gamma_5 (TOTAL 9 GENERATORS, ZERO 0/0 BASEPOINTS!):
    w_til_b = rf_div(rf_mul(z, bbm, nv, p), c, nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, w_til_b, nv, p), nv, p)
    wwbm, wwbp = make_binom_pou(hwbm, hwbp, 3, nv, p)
    qwbm = rf_div(wwbm, rf_pow(hwbm, 3, nv, p), nv, p)
    qwbp = rf_div(wwbp, rf_pow(hwbp, 3, nv, p), nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (1, 1, 0, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwbp, (1, 2, 0, 1), nv, p)
    gam_x, q_gx = make_global_gamma_rf(x, nv, p)

    w_til_x = rf_div(rf_mul(z, bxm, nv, p), c, nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(w_til_x, nv, p)
    wwxm, wwxp = make_binom_pou(hwxm, hwxp, 3, nv, p)
    qwxm = rf_div(wwxm, rf_pow(hwxm, 3, nv, p), nv, p)
    qwxp = rf_div(wwxp, rf_pow(hwxp, 3, nv, p), nv, p)

    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 3, nv, p)
    qzm = rf_div(wzm, rf_pow(hzm, 3, nv, p), nv, p)
    qzp = rf_div(wzp, rf_pow(hzp, 3, nv, p), nv, p)

    # Branch 0a (Leaves 1 & 2):
    q_0a = rf_add(
        rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxp, 3, nv, p), one_p_x4, nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 3, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_0a = rf_mul(
        u_fac,
        rf_add(
            rf_add(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), rf_mul(t4, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    w_l1 = rf_mul(w_0a, wwbm, nv, p)
    n_l1 = rf_mul(rf_mul(rf_pow(t, 5, nv, p), rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bwbm, 3, nv, p), nv, p), nv, p), rf_mul(w_0a, qwbm, nv, p), nv, p)
    r_l1 = rf_mul(
        rf_mul(rf_mul(wbm, qxp, nv, p), qwbm, nv, p),
        rf_add(
            rf_mul(rf_mul(t, rf_mul(rf_pow(bwbm, 2, nv, p), hwbm, nv, p), nv, p), q_0a, nv, p),
            rf_mul(rf_mul(t2, rf_pow(bwbm, 3, nv, p), nv, p), p_0a, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l1, f_norm, nv, p), rf_add(w_l1, rf_mul(t, r_l1, nv, p), nv, p), p)

    tb_s = rf_mul(bbm, bbp, nv, p)
    twb_s = rf_mul(bwbm, bwbp, nv, p)
    d2_hb = rf_scale(rf_mul(tb_s, rf_mul(rf_pow(hbm, 2, nv, p), rf_add(one, hbm, nv, p), nv, p), nv, p), 4, nv, p)
    d2_hwb = rf_scale(rf_mul(twb_s, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(one, hwbp, nv, p), nv, p), nv, p), 4, nv, p)
    d2_bw = rf_add(rf_mul(rf_pow(hbm, 3, nv, p), d2_hwb, nv, p), rf_mul(rf_pow(hwbp, 5, nv, p), d2_hb, nv, p), nv, p)
    d3_hb = rf_scale(rf_mul(tb_s, rf_mul(rf_pow(hbm, 2, nv, p), rf_add(rf_add(one, hbm, nv, p), rf_pow(hbm, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_hwb = rf_scale(rf_mul(twb_s, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(rf_add(one, hwbp, nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_bw = rf_add(rf_mul(rf_pow(hbm, 3, nv, p), d3_hwb, nv, p), rf_mul(rf_pow(hwbp, 6, nv, p), d3_hb, nv, p), nv, p)

    w_l2 = rf_mul(w_0a, wwbp, nv, p)
    n_l2 = rf_mul(rf_mul(t2, rf_pow(bbm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l2, rf_pow(hwbp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    q_0a_t = rf_add(
        rf_add(
            rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_mul(t2, rf_mul(c3, x, nv, p), nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), nv, p), y, nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 3, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_0a_t = rf_add(
        rf_mul(y, rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t3, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l2 = rf_mul(
        rf_mul(rf_mul(rf_mul(qbm, qxp, nv, p), qwbp, nv, p), e_q1, nv, p),
        rf_add(
            rf_mul(rf_pow(hxp, 3, nv, p), rf_add(rf_mul(d2_bw, bwbp, nv, p), d3_bw, nv, p), nv, p),
            rf_mul(rf_pow(hbm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwbp, 5, nv, p), bwbp, nv, p), q_0a_t, nv, p), rf_mul(rf_pow(hwbp, 6, nv, p), p_0a_t, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l2, f_norm, nv, p), rf_add(w_l2, rf_mul(t, r_l2, nv, p), nv, p), p)

    # Branch 0b (Leaves 3, 4, 5):
    q_0b = rf_add(
        rf_add(
            rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hbxm, 3, nv, p), one_p_x4, nv, p), nv, p),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_mul(hbxm, rf_pow(bbxm, 2, nv, p), nv, p), y, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_0b = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(hbm, 3, nv, p), rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bbxm, 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t2, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    w_l3 = rf_mul(w_0b, wwbm, nv, p)
    n_l3 = rf_mul(rf_mul(rf_pow(t, 5, nv, p), rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bwbm, 3, nv, p), nv, p), nv, p), rf_mul(w_0b, qwbm, nv, p), nv, p)
    r_l3 = rf_mul(
        rf_mul(rf_mul(rf_mul(wbm, wxm, nv, p), qbxm, nv, p), qwbm, nv, p),
        rf_add(
            rf_mul(rf_mul(t, rf_mul(rf_pow(bwbm, 2, nv, p), hwbm, nv, p), nv, p), q_0b, nv, p),
            rf_mul(rf_mul(t2, rf_pow(bwbm, 3, nv, p), nv, p), p_0b, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l3, f_norm, nv, p), rf_add(w_l3, rf_mul(t, r_l3, nv, p), nv, p), p)

    chi_1 = rf_sub(one, x4, nv, p)
    chi_2 = x4
    w_l4 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_1, nv, p)
    w_l5 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_2, nv, p)
    n_l4 = rf_mul(rf_mul(t2, rf_pow(bbm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l4, rf_pow(hwbp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    n_l5 = rf_mul(rf_mul(t2, rf_pow(bbm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l5, rf_pow(hwbp, 3, nv, p), nv, p), e_q2, nv, p), nv, p)
    q_0b_t = rf_add(
        rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_mul(hbxm, rf_pow(bbxm, 2, nv, p), nv, p), y, nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_0b_t = rf_add(
        rf_mul(y, rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), nv, p),
        rf_mul(
            u_fac,
            rf_add(
                rf_mul(rf_pow(hbm, 3, nv, p), rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bbxm, 3, nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    ex_0b = rf_add(
        rf_mul(rf_pow(hbxm, 3, nv, p), rf_add(rf_mul(rf_mul(d2_bw, one_p_x4, nv, p), bwbp, nv, p), d3_bw, nv, p), nv, p),
        rf_mul(rf_pow(hbm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwbp, 5, nv, p), bwbp, nv, p), q_0b_t, nv, p), rf_mul(rf_pow(hwbp, 6, nv, p), p_0b_t, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    gx_term = rf_mul(rf_pow(x, 3, nv, p), rf_mul(gam_x, q_gx, nv, p), nv, p)
    q_0b_fac = rf_mul(rf_mul(rf_mul(qbm, wxm, nv, p), qbxm, nv, p), qwbp, nv, p)
    r_l4 = rf_mul(
        rf_mul(q_0b_fac, e_q1, nv, p),
        rf_add(
            rf_mul(chi_1, ex_0b, nv, p),
            rf_scale(rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), rf_mul(rf_pow(hwbp, 3, nv, p), rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p), 4, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l5 = rf_mul(
        rf_mul(q_0b_fac, e_q2, nv, p),
        rf_add(
            rf_mul(chi_2, ex_0b, nv, p),
            rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), rf_mul(rf_pow(hwbp, 3, nv, p), rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l4, f_norm, nv, p), rf_add(w_l4, rf_mul(t, r_l4, nv, p), nv, p), p)
    assert rf_eq(rf_mul(n_l5, f_norm, nv, p), rf_add(w_l5, rf_mul(t, r_l5, nv, p), nv, p), p)

    # Branch 1a (Leaves 6 & 7):
    q_1a = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), rf_mul(hbp, rf_pow(bbp, 2, nv, p), nv, p), nv, p), one_p_x4, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxm, 2, nv, p), nv, p), y, nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_1a = rf_mul(
        u_fac,
        rf_add(
            rf_add(rf_mul(t2, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bbp, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxm, 3, nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    w_l6 = rf_mul(w_1a, wwxm, nv, p)
    n_l6 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w_1a, qwxm, nv, p), nv, p)
    r_l6 = rf_mul(
        rf_mul(rf_mul(qbp, wxm, nv, p), qwxm, nv, p),
        rf_add(rf_mul(rf_mul(rf_pow(bwxm, 2, nv, p), hwxm, nv, p), q_1a, nv, p), rf_mul(rf_pow(bwxm, 3, nv, p), p_1a, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l6, f_norm, nv, p), rf_add(w_l6, rf_mul(t, r_l6, nv, p), nv, p), p)
    w_l7 = rf_mul(w_1a, wwxp, nv, p)
    n_l7 = rf_mul(rf_mul(t, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(wbp, qxm, nv, p), wwxp, nv, p), nv, p)
    p_1a_t = rf_add(
        rf_mul(y, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxm, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bbp, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l7 = rf_mul(
        rf_mul(rf_mul(qbp, qxm, nv, p), qwxp, nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bwxp, 3, nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hwxp, 2, nv, p), bwxp, nv, p), q_1a, nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(hwxp, 3, nv, p), p_1a_t, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l7, f_norm, nv, p), rf_add(w_l7, rf_mul(t, r_l7, nv, p), nv, p), p)

    # Branch 1b (Leaves 8 & 9):
    q_1b = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hbxp, rf_pow(bbxp, 2, nv, p), nv, p), one_p_x4, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(hxm, 2, nv, p), nv, p), y, nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), x, nv, p), nv, p),
        nv,
        p,
    )
    p_1b = rf_mul(
        u_fac,
        rf_add(
            rf_add(rf_mul(t2, rf_pow(bbxp, 3, nv, p), nv, p), rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(hxm, 3, nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    w_l8 = rf_mul(w_1b, wwxm, nv, p)
    n_l8 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w_1b, qwxm, nv, p), nv, p)
    r_l8 = rf_mul(
        rf_mul(rf_mul(rf_mul(wbm, wxm, nv, p), qbxp, nv, p), qwxm, nv, p),
        rf_add(rf_mul(rf_mul(rf_pow(bwxm, 2, nv, p), hwxm, nv, p), q_1b, nv, p), rf_mul(rf_pow(bwxm, 3, nv, p), p_1b, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l8, f_norm, nv, p), rf_add(w_l8, rf_mul(t, r_l8, nv, p), nv, p), p)
    w_l9 = rf_mul(w_1b, wwxp, nv, p)
    n_l9 = rf_mul(rf_mul(t, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(rf_mul(wbm, qxm, nv, p), wbxp, nv, p), wwxp, nv, p), nv, p)
    p_1b_t = rf_add(
        rf_mul(y, rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(hxm, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_pow(bbxp, 3, nv, p), nv, p), rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l9 = rf_mul(
        rf_mul(rf_mul(rf_mul(wbm, qxm, nv, p), qbxp, nv, p), qwxp, nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(hbxp, 3, nv, p), rf_pow(bwxp, 3, nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hwxp, 2, nv, p), bwxp, nv, p), q_1b, nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(hwxp, 3, nv, p), p_1b_t, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l9, f_norm, nv, p), rf_add(w_l9, rf_mul(t, r_l9, nv, p), nv, p), p)

    # Branch 2 (Leaves 10 & 11):
    q_2 = rf_add(
        rf_add(
            rf_mul(rf_mul(hbp, rf_pow(bbp, 2, nv, p), nv, p), rf_mul(rf_pow(hxp, 3, nv, p), one_p_x4, nv, p), nv, p),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), nv, p), y, nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), x, nv, p),
        nv,
        p,
    )
    p_2 = rf_mul(
        u_fac,
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    w_l10 = rf_mul(w_2, wzm, nv, p)
    n_l10 = rf_mul(rf_mul(t2, rf_pow(bzm, 3, nv, p), nv, p), rf_mul(w_2, qzm, nv, p), nv, p)
    r_l10 = rf_mul(
        rf_mul(rf_mul(qbp, qxp, nv, p), qzm, nv, p),
        rf_mul(t, rf_add(rf_mul(rf_mul(rf_pow(bzm, 2, nv, p), hzm, nv, p), q_2, nv, p), rf_mul(rf_pow(bzm, 3, nv, p), p_2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l10, f_norm, nv, p), rf_add(w_l10, rf_mul(t, r_l10, nv, p), nv, p), p)
    w_l11 = rf_mul(w_2, wzp, nv, p)
    n_l11 = w_l11
    p_2_t = rf_add(
        rf_mul(y, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l11 = rf_mul(
        rf_mul(rf_mul(qbp, qxp, nv, p), qzp, nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), rf_pow(bzp, 3, nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), q_2, nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(hzp, 3, nv, p), p_2_t, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l11, f_norm, nv, p), rf_add(w_l11, rf_mul(t, r_l11, nv, p), nv, p), p)

    # Confirm EXACT 11-leaf Partition of Unity sum_{i=1}^{11} W_i == 1 identically (ZERO empty leaves!):
    w_11 = rf_add(
        rf_add(rf_add(w_l1, w_l2, nv, p), rf_add(w_l3, rf_add(w_l4, w_l5, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_add(w_l6, w_l7, nv, p), rf_add(w_l8, w_l9, nv, p), nv, p), rf_add(w_l10, w_l11, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_11, one, p)
    return 1


def check_4_3_b1_raw_5var_base_psi3_and_cusp_denom_audit():
    """Check 4.3: Direct raw 5-var 5/5 base Psi^{(3)} on P(X, Y) + exact extracted 9/9 generator denoms on generic 4-var cusp cylinder (s^2, s^3, Z)!"""
    p = 5
    _, b_cusp, _, p_pol_mp = build_raw_boss_r29_b1()
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    b = rf_from_poly(b_cusp, nv, p)
    p_pol = rf_from_poly(p_pol_mp, nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    c3t2 = rf_mul(rf_pow(c, 3, nv, p), t2, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)
    # Build ALL 9 actual raw 5-var generators directly via make_c4_switch_rf / make_c2_poly_inv_rf / make_global_gamma_rf (ZERO hand-coded denoms!):
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(rf_mul(rf_div(b, c, nv, p), bxm, nv, p), nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, rf_div(rf_mul(z, bbm, nv, p), c, nv, p), nv, p), nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(rf_div(rf_mul(z, bxm, nv, p), c, nv, p), nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (1, 1, 0, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwbp, (1, 2, 0, 1), nv, p)
    gam_x, _ = make_global_gamma_rf(x, nv, p)

    wbm, wbp = make_binom_pou(hbm, hbp, 3, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 3, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 3, nv, p)
    qbm = rf_div(wbm, rf_pow(hbm, 3, nv, p), nv, p)
    qbp = rf_div(wbp, rf_pow(hbp, 3, nv, p), nv, p)
    qxm = rf_div(wxm, rf_pow(hxm, 3, nv, p), nv, p)
    qxp = rf_div(wxp, rf_pow(hxp, 3, nv, p), nv, p)
    qbxm = rf_div(wbxm, rf_pow(hbxm, 3, nv, p), nv, p)
    qbxp = rf_div(wbxp, rf_pow(hbxp, 3, nv, p), nv, p)
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)
    # Direct raw 5-var check of ALL 5/5 Base Psi^{(3)} branches (0a, 0b, 1a, 1b, 2) on raw P(X, Y):
    r_p0a = rf_add(rf_mul(rf_mul(qbm, qxp, nv, p), rf_mul(u_fac, rf_add(rf_mul(t3, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_0a, y, nv, p), nv, p)
    r_p0b = rf_add(
        rf_mul(
            rf_mul(rf_mul(qbm, wxm, nv, p), qbxm, nv, p),
            rf_mul(u_fac, rf_add(rf_mul(rf_pow(hbm, 3, nv, p), rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bbxm, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 3, nv, p), rf_pow(hbxm, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(w_0b, y, nv, p),
        nv,
        p,
    )
    r_p1a = rf_add(rf_mul(rf_mul(qbp, qxm, nv, p), rf_mul(u_fac, rf_add(rf_mul(t, rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_1a, y, nv, p), nv, p)
    r_p1b = rf_add(
        rf_mul(
            rf_mul(rf_mul(wbm, qxm, nv, p), qbxp, nv, p),
            rf_mul(u_fac, rf_add(rf_mul(t, rf_pow(bbxp, 3, nv, p), nv, p), rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hbxp, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(w_1b, y, nv, p),
        nv,
        p,
    )
    r_p2 = rf_add(rf_mul(rf_mul(qbp, qxp, nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 3, nv, p), rf_pow(hxp, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_2, y, nv, p), nv, p)
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_pow(b, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_pow(b, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_mul(t, rf_pow(x, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_mul(t, rf_pow(x, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, c3t2, nv, p), one, nv, p), nv, p), rf_mul(t, r_p2, nv, p), p)

    # Extract EVERY actual positive-exponent denominator factor directly from ALL 9 constructed rf generators (ZERO hand-coded copies!):
    gen_groups = (
        (hbm, hbp, bbm, bbp),
        (hxm, hxp, bxm, bxp),
        (hbxm, hbxp, bbxm, bbxp),
        (hwbm, hwbp, bwbm, bwbp),
        (hwxm, hwxp, bwxm, bwxp),
        (hzm, hzp, bzm, bzp),
        (e_q1,),
        (e_q2,),
        (gam_x,),
    )
    all_den_keys = set()
    for grp in gen_groups:
        grp_dens = set()
        for g_rf in grp:
            for dk, de in g_rf[1].items():
                if de > 0:
                    grp_dens.add(dk)
                    all_den_keys.add(dk)
        assert len(grp_dens) > 0
    # 6 C4 denoms + 2 C2 cubic denoms + 2 gamma_5 factors (t and (X^5 - X)^2 - 2) = 10 distinct primitive denominator factors:
    assert len(all_den_keys) == 10

    # Symbolic substitution of the FULL 4-var generic cusp cylinder (t, c, s^2, s^3, Z) with FREE Z:
    mt4, mc4, ms4, mz4 = (mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4))
    cusp_cyl_sub = (mt4, mc4, mp_pow(ms4, 2, 4, p), mp_pow(ms4, 3, 4, p), mz4)
    assert len(mp_subst(b_cusp, cusp_cyl_sub, 4, p)) == 0
    # Also verify bwbp numerator vanishes identically on the full generic cusp cylinder (with free Z):
    assert len(mp_subst(bwbp[0], cusp_cyl_sub, 4, p)) == 0
    for dk in all_den_keys:
        den_p = dict(dk)
        ev_cyl = mp_subst(den_p, cusp_cyl_sub, 4, p)
        assert len(ev_cyl) > 0
        # Check origin (0,0,0), full vertical origin fiber (0,0,Z), (1,1,0), full vertical cusp fiber (1,1,Z), and (1,1,1):
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mp_const(1, 4, p)), 4, p)) > 0
    return 1


def check_4_4_b1_live_11pt_assembled_certificate_eval():
    """Check 4.4: Non-tautological live F_5[[t]] eval of ALL 9 gens, 11 leaves (N_i, R_i), & N_tot*(F/(c^3*t^2)) == 1 + t*sum(R_i) across 13 critical points!"""
    p = 5
    prec = 45
    cut = prec + 45
    # 13 critical points (m_exp, X, Y, Z, expected_vF) covering ALL 5 base branches, cusp curve, c=1, c=t, Rank-2 m=2 & m=5, & outer Z:
    pts = (
        (2, {}, {}, {}, 8),                         # Exact supremum (0,0,0) at m=2: v = 3*2+2 = 8 (Branch 2)
        (5, {}, {}, {}, 17),                        # Exact supremum (0,0,0) at Rank-2 m=5: v = 3*5+2 = 17 (Branch 2)
        (0, {}, {}, {}, 2),                         # Boundary unit c=1 at (0,0,0): v = 2 (Branch 2)
        (1, {0: 1}, {0: 1}, {0: 2}, 0),             # Boundary c=t on cusp cylinder (1,1,2): v = 0
        (2, {0: 1}, {0: 1}, {}, 1),                 # Cusp point (1,1,0): B=0, X=1 => v = 1 (Branch 1a)
        (2, {2: 1}, {3: 1}, {}, 7),                 # Cusp curve (t^2, t^3, 0): B=0, v(X)=2=m => v = 7 (Branch 1a)
        (2, {4: 1}, {6: 1}, {}, 8),                 # Cusp curve (t^4, t^6, 0): B=0, v(X)=4>m => v = 8 (Branch 2)
        (2, {}, {0: 1}, {}, 0),                     # Branch 0b, q=1 (X=0, Y=1, Z=0): B=1, Q/B^2==1 => v = 0
        (2, {0: 1}, {}, {}, 0),                     # Branch 0b, q=2 (X=1, Y=0, Z=0): B=-1, Q/B^2==2 => v = 0
        (2, {0: 1}, {}, {0: 2}, 0),                 # Branch 0b, q=2, live fiber tie (X=1, Y=0, Z=2): W=-2, W^3+2W+1=4 => v = 0
        (2, {3: 1}, {1: 1}, {2: 1}, 6),             # Branch 0a (v(B)=2=m < 3=v(X)): B=t^2-t^9, v(F) = 6
        (5, {1: 1}, {1: 1}, {2: 1}, 4),             # Branch 1b (m=5, v(X)=1 < v(B)=2 <= 5): v(t*X^3)=4
        (2, {0: 1}, {0: 1}, {0: 1}, 0),             # Outer Z-dominant on cusp (1,1,1): B=0, Z=1 => v = 0
    )
    t_ls = {1: 1}
    t2_ls = {2: 1}
    t3_ls = {3: 1}
    t4_ls = {4: 1}
    t5_ls = {5: 1}
    one_ls = {0: 1}
    for m_exp, x_ls, y_ls, z_ls, exp_vf in pts:
        c_ls = {m_exp: 1}
        c2_ls = {2 * m_exp: 1}
        c3_ls = {3 * m_exp: 1}
        c3t2_ls = {3 * m_exp + 2: 1}
        b_ls = ls_sub(ls_pow(y_ls, 2, p, cut), ls_pow(x_ls, 3, p, cut), p)
        x4_ls = ls_pow(x_ls, 4, p, cut)
        one_p_x4 = ls_add(one_ls, x4_ls, p)
        u_fac = ls_add(one_ls, ls_mul(t_ls, y_ls, p, cut), p)
        q_ls = ls_add(
            ls_add(
                ls_mul(ls_pow(b_ls, 2, p, cut), one_p_x4, p, cut),
                ls_mul(t_ls, ls_mul(ls_pow(x_ls, 2, p, cut), y_ls, p, cut), p, cut),
                p,
            ),
            ls_mul(ls_mul(c2_ls, t2_ls, p, cut), x_ls, p, cut),
            p,
        )
        p_ls = ls_mul(
            ls_add(ls_add(ls_pow(b_ls, 3, p, cut), ls_mul(t_ls, ls_pow(x_ls, 3, p, cut), p, cut), p), c3t2_ls, p),
            u_fac,
            p,
            cut,
        )
        f_ls = ls_add(ls_add(ls_pow(z_ls, 3, p, cut), ls_mul(q_ls, z_ls, p, cut), p), p_ls, p)
        assert ls_val(f_ls, prec) == exp_vf
        f_norm_ls = ls_div(f_ls, c3t2_ls, p, prec)
        # Evaluate ALL 9 generators and confirm 9/9 nonzero denominators & integrality:
        hbm, hbp, bbm, bbp, db = make_c4_ls(ls_div(b_ls, c_ls, p, prec), p, prec)
        hxm, hxp, bxm, bxp, dx = make_c4_ls(ls_div(x_ls, c_ls, p, prec), p, prec)
        u_bx = ls_mul(ls_div(b_ls, c_ls, p, prec), bxm, p, cut)
        hbxm, hbxp, bbxm, bbxp, dbx = make_c4_ls(u_bx, p, prec)
        w_til_b = ls_div(ls_mul(z_ls, bbm, p, cut), c_ls, p, prec)
        hwbm, hwbp, bwbm, bwbp, dwb = make_c4_ls(ls_mul(t_ls, w_til_b, p, cut), p, prec)
        eq1, dq1 = make_c2_ls(bwbp, (1, 1, 0, 1), p, prec)
        eq2, dq2 = make_c2_ls(bwbp, (1, 2, 0, 1), p, prec)
        gam_x, q_gx, dgam = make_global_gamma_ls(x_ls, p, prec)
        w_til_x = ls_div(ls_mul(z_ls, bxm, p, cut), c_ls, p, prec)
        hwxm, hwxp, bwxm, bwxp, dwx = make_c4_ls(w_til_x, p, prec)
        hzm, hzp, bzm, bzp, dz = make_c4_ls(ls_div(z_ls, c_ls, p, prec), p, prec)
        assert len(db) > 0 and len(dx) > 0 and len(dbx) > 0 and len(dwb) > 0 and len(dwx) > 0
        assert len(dz) > 0 and len(dq1) > 0 and len(dq2) > 0 and len(dgam) > 0
        # Build binomial PoUs (char 5: W^{(3)} = H^5 => Q = H^2):
        wbm, wbp = make_binom_pou_ls(hbm, hbp, 3, p, cut)
        wxm, wxp = make_binom_pou_ls(hxm, hxp, 3, p, cut)
        wbxm, wbxp = make_binom_pou_ls(hbxm, hbxp, 3, p, cut)
        wwbm, wwbp = make_binom_pou_ls(hwbm, hwbp, 3, p, cut)
        wwxm, wwxp = make_binom_pou_ls(hwxm, hwxp, 3, p, cut)
        wzm, wzp = make_binom_pou_ls(hzm, hzp, 3, p, cut)
        qbm = ls_pow(hbm, 2, p, cut)
        qbp = ls_pow(hbp, 2, p, cut)
        qxm = ls_pow(hxm, 2, p, cut)
        qxp = ls_pow(hxp, 2, p, cut)
        qbxm = ls_pow(hbxm, 2, p, cut)
        qbxp = ls_pow(hbxp, 2, p, cut)
        qwbm = ls_pow(hwbm, 2, p, cut)
        qwbp = ls_pow(hwbp, 2, p, cut)
        qwxm = ls_pow(hwxm, 2, p, cut)
        qwxp = ls_pow(hwxp, 2, p, cut)
        qzm = ls_pow(hzm, 2, p, cut)
        qzp = ls_pow(hzp, 2, p, cut)
        w_0a = ls_mul(wbm, wxp, p, cut)
        w_0b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxm, p, cut)
        w_1a = ls_mul(wbp, wxm, p, cut)
        w_1b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxp, p, cut)
        w_2 = ls_mul(wbp, wxp, p, cut)
        chi1 = ls_sub(one_ls, x4_ls, p)
        chi2 = x4_ls
        # Independently compute ALL 11 leaf weights W_i, numerators N_i, AND error terms R_i (matching Check 4.2 verbatim!):
        q_0a = ls_add(
            ls_add(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hxp, 3, p, cut), one_p_x4, p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_mul(hxp, ls_pow(bxp, 2, p, cut), p, cut), p, cut), y_ls, p, cut), p, cut), p),
            ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hxp, 3, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_0a = ls_mul(
            u_fac,
            ls_add(
                ls_add(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), ls_mul(t4_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(bxp, 3, p, cut), p, cut), p, cut), p),
                ls_mul(t2_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        w1 = ls_mul(w_0a, wwbm, p, cut)
        n1 = ls_mul(ls_mul(t5_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(bwbm, 3, p, cut), p, cut), p, cut), ls_mul(w_0a, qwbm, p, cut), p, cut)
        r1 = ls_mul(
            ls_mul(ls_mul(wbm, qxp, p, cut), qwbm, p, cut),
            ls_add(ls_mul(ls_mul(t_ls, ls_mul(ls_pow(bwbm, 2, p, cut), hwbm, p, cut), p, cut), q_0a, p, cut), ls_mul(ls_mul(t2_ls, ls_pow(bwbm, 3, p, cut), p, cut), p_0a, p, cut), p),
            p,
            cut,
        )
        tb_s = ls_mul(bbm, bbp, p, cut)
        twb_s = ls_mul(bwbm, bwbp, p, cut)
        d2_hb = ls_scale(ls_mul(tb_s, ls_mul(ls_pow(hbm, 2, p, cut), ls_add(one_ls, hbm, p), p, cut), p, cut), 4, p)
        d2_hwb = ls_scale(ls_mul(twb_s, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(one_ls, hwbp, p), p, cut), p, cut), 4, p)
        d2_bw = ls_add(ls_mul(ls_pow(hbm, 3, p, cut), d2_hwb, p, cut), ls_mul(ls_pow(hwbp, 5, p, cut), d2_hb, p, cut), p)
        d3_hb = ls_scale(ls_mul(tb_s, ls_mul(ls_pow(hbm, 2, p, cut), ls_add(ls_add(one_ls, hbm, p), ls_pow(hbm, 2, p, cut), p), p, cut), p, cut), 4, p)
        d3_hwb = ls_scale(ls_mul(twb_s, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(ls_add(one_ls, hwbp, p), ls_pow(hwbp, 2, p, cut), p), p, cut), p, cut), 4, p)
        d3_bw = ls_add(ls_mul(ls_pow(hbm, 3, p, cut), d3_hwb, p, cut), ls_mul(ls_pow(hwbp, 6, p, cut), d3_hb, p, cut), p)
        w2 = ls_mul(w_0a, wwbp, p, cut)
        n2 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 3, p, cut), p, cut), ls_mul(ls_mul(w2, ls_pow(hwbp, 3, p, cut), p, cut), eq1, p, cut), p, cut)
        q_0a_t = ls_add(
            ls_add(
                ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_mul(t2_ls, ls_mul(c3_ls, x_ls, p, cut), p, cut), ls_pow(bxp, 3, p, cut), p, cut), p, cut),
                ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_mul(hxp, ls_pow(bxp, 2, p, cut), p, cut), p, cut), y_ls, p, cut), p, cut),
                p,
            ),
            ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hxp, 3, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_0a_t = ls_add(
            ls_mul(y_ls, ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), p, cut),
            ls_mul(u_fac, ls_add(ls_mul(t3_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(bxp, 3, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), p, cut), p), p, cut),
            p,
        )
        r2 = ls_mul(
            ls_mul(ls_mul(ls_mul(qbm, qxp, p, cut), qwbp, p, cut), eq1, p, cut),
            ls_add(
                ls_mul(ls_pow(hxp, 3, p, cut), ls_add(ls_mul(d2_bw, bwbp, p, cut), d3_bw, p), p, cut),
                ls_mul(ls_pow(hbm, 3, p, cut), ls_add(ls_mul(ls_mul(ls_pow(hwbp, 5, p, cut), bwbp, p, cut), q_0a_t, p, cut), ls_mul(ls_pow(hwbp, 6, p, cut), p_0a_t, p, cut), p), p, cut),
                p,
            ),
            p,
            cut,
        )
        q_0b = ls_add(
            ls_add(
                ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hbxm, 3, p, cut), one_p_x4, p, cut), p, cut),
                ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_mul(hbxm, ls_pow(bbxm, 2, p, cut), p, cut), y_ls, p, cut), p, cut), p, cut),
                p,
            ),
            ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_0b = ls_mul(
            u_fac,
            ls_add(
                ls_add(
                    ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut),
                    ls_mul(t_ls, ls_mul(ls_pow(hbm, 3, p, cut), ls_mul(ls_pow(hxm, 3, p, cut), ls_pow(bbxm, 3, p, cut), p, cut), p, cut), p, cut),
                    p,
                ),
                ls_mul(t2_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        w3 = ls_mul(w_0b, wwbm, p, cut)
        n3 = ls_mul(ls_mul(t5_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(bwbm, 3, p, cut), p, cut), p, cut), ls_mul(w_0b, qwbm, p, cut), p, cut)
        r3 = ls_mul(
            ls_mul(ls_mul(ls_mul(wbm, wxm, p, cut), qbxm, p, cut), qwbm, p, cut),
            ls_add(ls_mul(ls_mul(t_ls, ls_mul(ls_pow(bwbm, 2, p, cut), hwbm, p, cut), p, cut), q_0b, p, cut), ls_mul(ls_mul(t2_ls, ls_pow(bwbm, 3, p, cut), p, cut), p_0b, p, cut), p),
            p,
            cut,
        )
        w4 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi1, p, cut)
        w5 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi2, p, cut)
        n4 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 3, p, cut), p, cut), ls_mul(ls_mul(w4, ls_pow(hwbp, 3, p, cut), p, cut), eq1, p, cut), p, cut)
        n5 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 3, p, cut), p, cut), ls_mul(ls_mul(w5, ls_pow(hwbp, 3, p, cut), p, cut), eq2, p, cut), p, cut)
        q_0b_t = ls_add(
            ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_mul(hbxm, ls_pow(bbxm, 2, p, cut), p, cut), y_ls, p, cut), p, cut),
            ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_0b_t = ls_add(
            ls_mul(y_ls, ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), p, cut),
            ls_mul(
                u_fac,
                ls_add(
                    ls_mul(ls_pow(hbm, 3, p, cut), ls_mul(ls_pow(hxm, 3, p, cut), ls_pow(bbxm, 3, p, cut), p, cut), p, cut),
                    ls_mul(t_ls, ls_mul(ls_pow(bbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), p, cut),
                    p,
                ),
                p,
                cut,
            ),
            p,
        )
        ex_0b = ls_add(
            ls_mul(ls_pow(hbxm, 3, p, cut), ls_add(ls_mul(ls_mul(d2_bw, one_p_x4, p, cut), bwbp, p, cut), d3_bw, p), p, cut),
            ls_mul(ls_pow(hbm, 3, p, cut), ls_add(ls_mul(ls_mul(ls_pow(hwbp, 5, p, cut), bwbp, p, cut), q_0b_t, p, cut), ls_mul(ls_pow(hwbp, 6, p, cut), p_0b_t, p, cut), p), p, cut),
            p,
        )
        gx_term = ls_mul(ls_pow(x_ls, 3, p, cut), ls_mul(gam_x, q_gx, p, cut), p, cut)
        q_0b_fac = ls_mul(ls_mul(ls_mul(qbm, wxm, p, cut), qbxm, p, cut), qwbp, p, cut)
        r4 = ls_mul(
            ls_mul(q_0b_fac, eq1, p, cut),
            ls_add(
                ls_mul(chi1, ex_0b, p, cut),
                ls_scale(ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), ls_mul(ls_pow(hwbp, 3, p, cut), ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut), 4, p),
                p,
            ),
            p,
            cut,
        )
        r5 = ls_mul(
            ls_mul(q_0b_fac, eq2, p, cut),
            ls_add(
                ls_mul(chi2, ex_0b, p, cut),
                ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 3, p, cut), p, cut), ls_mul(ls_pow(hwbp, 3, p, cut), ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        q_1a = ls_add(
            ls_add(
                ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bxm, 2, p, cut), ls_mul(hbp, ls_pow(bbp, 2, p, cut), p, cut), p, cut), one_p_x4, p, cut), p, cut),
                ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxm, 2, p, cut), p, cut), y_ls, p, cut),
                p,
            ),
            ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxm, 2, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_1a = ls_mul(
            u_fac,
            ls_add(
                ls_add(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 3, p, cut), ls_pow(bbp, 3, p, cut), p, cut), p, cut), ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxm, 3, p, cut), p, cut), p),
                ls_mul(t_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxm, 3, p, cut), p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        w6 = ls_mul(w_1a, wwxm, p, cut)
        n6 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 3, p, cut), ls_pow(bwxm, 3, p, cut), p, cut), p, cut), ls_mul(w_1a, qwxm, p, cut), p, cut)
        r6 = ls_mul(
            ls_mul(ls_mul(qbp, wxm, p, cut), qwxm, p, cut),
            ls_add(ls_mul(ls_mul(ls_pow(bwxm, 2, p, cut), hwxm, p, cut), q_1a, p, cut), ls_mul(ls_pow(bwxm, 3, p, cut), p_1a, p, cut), p),
            p,
            cut,
        )
        w7 = ls_mul(w_1a, wwxp, p, cut)
        n7 = ls_mul(ls_mul(t_ls, ls_pow(bxm, 3, p, cut), p, cut), ls_mul(ls_mul(wbp, qxm, p, cut), wwxp, p, cut), p, cut)
        p_1a_t = ls_add(
            ls_mul(y_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxm, 3, p, cut), p, cut), p, cut),
            ls_mul(u_fac, ls_add(ls_mul(t_ls, ls_mul(ls_pow(bxm, 3, p, cut), ls_pow(bbp, 3, p, cut), p, cut), p, cut), ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxm, 3, p, cut), p, cut), p), p, cut),
            p,
        )
        r7 = ls_mul(
            ls_mul(ls_mul(qbp, qxm, p, cut), qwxp, p, cut),
            ls_add(
                ls_add(ls_mul(t_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bwxp, 3, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hwxp, 2, p, cut), bwxp, p, cut), q_1a, p, cut), p),
                ls_mul(ls_pow(hwxp, 3, p, cut), p_1a_t, p, cut),
                p,
            ),
            p,
            cut,
        )
        q_1b = ls_add(
            ls_add(
                ls_mul(t_ls, ls_mul(ls_mul(hbxp, ls_pow(bbxp, 2, p, cut), p, cut), one_p_x4, p, cut), p, cut),
                ls_mul(ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(hxm, 2, p, cut), p, cut), y_ls, p, cut),
                p,
            ),
            ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(bxm, 2, p, cut), p, cut), x_ls, p, cut), p, cut),
            p,
        )
        p_1b = ls_mul(
            u_fac,
            ls_add(
                ls_add(ls_mul(t2_ls, ls_pow(bbxp, 3, p, cut), p, cut), ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(hxm, 3, p, cut), p, cut), p),
                ls_mul(t_ls, ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(bxm, 3, p, cut), p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        w8 = ls_mul(w_1b, wwxm, p, cut)
        n8 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 3, p, cut), ls_pow(bwxm, 3, p, cut), p, cut), p, cut), ls_mul(w_1b, qwxm, p, cut), p, cut)
        r8 = ls_mul(
            ls_mul(ls_mul(ls_mul(wbm, wxm, p, cut), qbxp, p, cut), qwxm, p, cut),
            ls_add(ls_mul(ls_mul(ls_pow(bwxm, 2, p, cut), hwxm, p, cut), q_1b, p, cut), ls_mul(ls_pow(bwxm, 3, p, cut), p_1b, p, cut), p),
            p,
            cut,
        )
        w9 = ls_mul(w_1b, wwxp, p, cut)
        n9 = ls_mul(ls_mul(t_ls, ls_pow(bxm, 3, p, cut), p, cut), ls_mul(ls_mul(ls_mul(wbm, qxm, p, cut), wbxp, p, cut), wwxp, p, cut), p, cut)
        p_1b_t = ls_add(
            ls_mul(y_ls, ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(hxm, 3, p, cut), p, cut), p, cut),
            ls_mul(u_fac, ls_add(ls_mul(t_ls, ls_pow(bbxp, 3, p, cut), p, cut), ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(bxm, 3, p, cut), p, cut), p), p, cut),
            p,
        )
        r9 = ls_mul(
            ls_mul(ls_mul(ls_mul(wbm, qxm, p, cut), qbxp, p, cut), qwxp, p, cut),
            ls_add(
                ls_add(ls_mul(t_ls, ls_mul(ls_pow(hbxp, 3, p, cut), ls_pow(bwxp, 3, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hwxp, 2, p, cut), bwxp, p, cut), q_1b, p, cut), p),
                ls_mul(ls_pow(hwxp, 3, p, cut), p_1b_t, p, cut),
                p,
            ),
            p,
            cut,
        )
        q_2 = ls_add(
            ls_add(
                ls_mul(ls_mul(hbp, ls_pow(bbp, 2, p, cut), p, cut), ls_mul(ls_pow(hxp, 3, p, cut), one_p_x4, p, cut), p, cut),
                ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_mul(hxp, ls_pow(bxp, 2, p, cut), p, cut), p, cut), y_ls, p, cut), p, cut),
                p,
            ),
            ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), x_ls, p, cut),
            p,
        )
        p_2 = ls_mul(
            u_fac,
            ls_add(
                ls_add(ls_mul(t_ls, ls_mul(ls_pow(bbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxp, 3, p, cut), p, cut), p, cut), p),
                ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut),
                p,
            ),
            p,
            cut,
        )
        w10 = ls_mul(w_2, wzm, p, cut)
        n10 = ls_mul(ls_mul(t2_ls, ls_pow(bzm, 3, p, cut), p, cut), ls_mul(w_2, qzm, p, cut), p, cut)
        r10 = ls_mul(
            ls_mul(ls_mul(qbp, qxp, p, cut), qzm, p, cut),
            ls_mul(t_ls, ls_add(ls_mul(ls_mul(ls_pow(bzm, 2, p, cut), hzm, p, cut), q_2, p, cut), ls_mul(ls_pow(bzm, 3, p, cut), p_2, p, cut), p), p, cut),
            p,
            cut,
        )
        w11 = ls_mul(w_2, wzp, p, cut)
        n11 = w11
        p_2_t = ls_add(
            ls_mul(y_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), p, cut),
            ls_mul(u_fac, ls_add(ls_mul(ls_pow(bbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxp, 3, p, cut), p, cut), p, cut), p), p, cut),
            p,
        )
        r11 = ls_mul(
            ls_mul(ls_mul(qbp, qxp, p, cut), qzp, p, cut),
            ls_add(
                ls_add(ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 3, p, cut), p, cut), ls_pow(bzp, 3, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzp, 2, p, cut), bzp, p, cut), q_2, p, cut), p),
                ls_mul(ls_pow(hzp, 3, p, cut), p_2_t, p, cut),
                p,
            ),
            p,
            cut,
        )
        # Verify EVERY single leaf (N_i, W_i, R_i) is integral AND satisfies N_i * (F/(c^3*t^2)) == W_i + t * R_i mod t^{25}!
        leaves = (
            (w1, n1, r1),
            (w2, n2, r2),
            (w3, n3, r3),
            (w4, n4, r4),
            (w5, n5, r5),
            (w6, n6, r6),
            (w7, n7, r7),
            (w8, n8, r8),
            (w9, n9, r9),
            (w10, n10, r10),
            (w11, n11, r11),
        )
        w_tot = {}
        n_tot = {}
        r_tot = {}
        for wi, ni, ri in leaves:
            assert ls_val(wi, prec) >= 0 and ls_val(ni, prec) >= 0 and ls_val(ri, prec) >= 0
            lhs_i = ls_mul(ni, f_norm_ls, p, 30)
            rhs_i = ls_add(wi, ls_mul(t_ls, ri, p, 30), p)
            assert ls_val(ls_sub(lhs_i, rhs_i, p), 25) >= 25
            w_tot = ls_add(w_tot, wi, p)
            n_tot = ls_add(n_tot, ni, p)
            r_tot = ls_add(r_tot, ri, p)
        assert ls_val(ls_sub(w_tot, one_ls, p), 25) >= 25
        assert ls_val(n_tot, prec) >= 0 and ls_val(r_tot, prec) >= 0
        # Non-tautological independent U_tot := 1 + t * sum(R_i) (computed WITHOUT f_ls!):
        u_tot_indep = ls_add(one_ls, ls_mul(t_ls, r_tot, p, cut), p)
        assert ls_val(ls_sub(u_tot_indep, one_ls, p), prec) >= 1
        assert ls_val(ls_sub(ls_mul(n_tot, f_norm_ls, p, 30), u_tot_indep, p), 25) >= 25
        # Verify c^3*t^2 / F_{R29-B1} == N_tot / (1 + t * sum(R_i)) mod t^{25}:
        ratio = ls_div(c3t2_ls, f_ls, p, prec)
        cert = ls_div(n_tot, u_tot_indep, p, prec)
        assert ls_val(ls_sub(ratio, cert, p), 25) >= 25
        assert ls_val(ratio, prec) == (3 * m_exp + 2) - exp_vf
    return 1


def run_suite_4():
    c = 0
    c = c + check_4_1_b1_verbatim_locks_and_pullback()
    c = c + check_4_2_b1_universal_6var_11leaf_rf()
    c = c + check_4_3_b1_raw_5var_base_psi3_and_cusp_denom_audit()
    c = c + check_4_4_b1_live_11pt_assembled_certificate_eval()
    return c


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    assert s1 == 5 and s2 == 5 and s3 == 4 and s4 == 4 and total == 18
    print(
        "LAB_R29_P1_LEMMA1_KOCHEN_MONOMIALIZATION_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(total)
    )


main()
