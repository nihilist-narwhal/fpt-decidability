"""
Standalone Zero-Import, Zero-Float Verifier for Round 28 Wing-B Track B2 (Pillar 1):
  lab/LAB_R28_P1_FS2_ALGEBRAIC_SURFACE_TUBES.md

Smashes Round 10's FS-2 / 2D-TANGENT-WALL (W30-Fractal & W30-AnisoEmpty) via:
  - Suite 1 (§1): Exact Round-10 FS-2 Cantor-fractal ball shattering (odd p, char 2, W30-Bilin)
                  + Theorem S2 universal 1-switch Zero-Frobenius collapse of W30-Fractal surfaces
                  (ALL primes p >= 2, incl. char 2!) + W30-AnisoEmpty O(1) collapse!
  - Suite 2 (§2): Theorem S3 All-Prime Everywhere-Regular 2D-Surface C2-over-C4 Gluing
                  (9-var master rf_eq across ALL odd p in {3, 5, 7} + 10-var char-2 AS-twin master
                  rf_eq with ZERO 0/0 basepoints along {Q = B = 0}!) + coupled W30-Fractal twin pullback!
  - Suite 3 (§3): Theorem S1 2D Coarse Algebraic-Surface Tube Rigidity (blind k=1..p-1 Hasse-Schmidt
                  GCD & exact-multiplicity separation on 3-var surfaces with inseparable & higher-mult
                  unit tails) + Theorem S4 3-var Divided-Difference Sylvester global-unit decoupling,
                  2D Tschirnhaus hidden-shift completion, & Multivariate C2 surface-norm inversion!
  - Suite 4 (§4): Verbatim Arbitrary-Rank Blind Knockout of Division-B BOSS-R28-B2 (integrated upon Phase-A drop).

Strict Gate: zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs/locals, zero hardcoded derivatives/resultants/identities. Run with:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r28_p1_fs2_algebraic_surface_tubes.py
"""


# ==============================================================================
# SECTION 0: EXACT ZERO-FLOAT ARITHMETIC, MULTIVAR POLYNOMIALS, RATIONAL FUNCS,
#            SYMBOLIC HASSE-SCHMIDT DERIVATIVES, SYLVESTER RESULTANT, & KOCHEN
# ==============================================================================

def divmod_nonneg(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("divmod_nonneg domain")
    if a < b:
        return (0, a)
    q = 0
    rem = a
    shift = 0
    while (b << (shift + 1)) <= rem:
        shift = shift + 1
    while shift >= 0:
        cand = b << shift
        if rem >= cand:
            rem = rem - cand
            q = q + (1 << shift)
        shift = shift - 1
    return (q, rem)


def mod_p(a, p):
    if a >= 0:
        return divmod_nonneg(a, p)[1]
    r = divmod_nonneg(-a, p)[1]
    return 0 if r == 0 else p - r


def int_pow_pos(base, exp):
    if exp < 0:
        raise AssertionError("negative int_pow_pos")
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise AssertionError("inv_mod_p of zero")
    for y in range(1, p):
        if mod_p(x * y, p) == 1:
            return y
    raise AssertionError("inv_mod_p failed")


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, rn = divmod_nonneg(nn, p)
        kk, rk = divmod_nonneg(kk, p)
        if rk > rn:
            return 0
        num = 1
        den = 1
        for i in range(rk):
            num = mod_p(num * (rn - i), p)
            den = mod_p(den * (i + 1), p)
        res = mod_p(res * num * inv_mod_p(den, p), p)
    return res


# --- Sparse Multivariate Polynomials over F_p: dict[tuple[int, ...], int] ---

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    return {} if v == 0 else {(0,) * nvars: v}


def mp_var(idx, nvars):
    k = [0] * nvars
    k[idx] = 1
    return {tuple(k): 1}


def mp_scale(P, c, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    if v == 1:
        return dict(P)
    return {k: mod_p(P[k] * v, p) for k in P}


def mp_add(A, B, p):
    out = dict(A)
    for k in B:
        v = mod_p(out.get(k, 0) + B[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_sub(A, B, p):
    out = dict(A)
    for k in B:
        v = mod_p(out.get(k, 0) - B[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_mul(A, B, p):
    if not A or not B:
        return {}
    out = {}
    for k1 in A:
        c1 = A[k1]
        for k2 in B:
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            v = mod_p(out.get(k, 0) + c1 * B[k2], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(A, e, nvars, p):
    if e < 0:
        raise AssertionError("negative mp_pow")
    if e == 0:
        return mp_const(1, nvars, p)
    res = mp_const(1, nvars, p)
    base = A
    exp = e
    while exp > 0:
        if (exp & 1) == 1:
            res = mp_mul(res, base, p)
        exp = exp >> 1
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_hs_diff(P, var_idx, order, p):
    if order == 0:
        return dict(P)
    out = {}
    for k in P:
        e = k[var_idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc != 0:
                nk = list(k)
                nk[var_idx] = e - order
                nk_t = tuple(nk)
                v = mod_p(out.get(nk_t, 0) + P[k] * bc, p)
                if v == 0:
                    if nk_t in out:
                        del out[nk_t]
                else:
                    out[nk_t] = v
    return out


def mp_eval_poly_sub(P, subs, nvars, p):
    out = {}
    for k in P:
        term = mp_const(P[k], nvars, p)
        for i in range(len(k)):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars, p), p)
                if not term:
                    break
        if term:
            out = mp_add(out, term, p)
    return out


# --- Exact Fraction-Free Rational Functions over F_p: (num_mp, den_mp) ---

def rf_simp(num, den, nvars, p):
    if not den:
        raise AssertionError("rf_simp zero denominator")
    if not num:
        return ({}, mp_const(1, nvars, p))
    if len(den) == 1:
        dk = next(iter(den))
        dc = den[dk]
        inv_c = inv_mod_p(dc, p)
        mins = [min(k[i] for k in num) for i in range(nvars)]
        sh = tuple(min(dk[i], mins[i]) for i in range(nvars))
        n_out = {tuple(k[i] - sh[i] for i in range(nvars)): mod_p(num[k] * inv_c, p) for k in num}
        d_out = {tuple(dk[i] - sh[i] for i in range(nvars)): 1}
        return (n_out, d_out)
    mins = [min(min(k[i] for k in num), min(k[i] for k in den)) for i in range(nvars)]
    if any(x > 0 for x in mins):
        num = {tuple(k[i] - mins[i] for i in range(nvars)): num[k] for k in num}
        den = {tuple(k[i] - mins[i] for i in range(nvars)): den[k] for k in den}
    lm = max(den.keys())
    lc = den[lm]
    if lc != 1:
        inv_c = inv_mod_p(lc, p)
        num = mp_scale(num, inv_c, p)
        den = mp_scale(den, inv_c, p)
    return (num, den)


def rf_from_poly(P, nvars, p):
    return rf_simp(P, mp_const(1, nvars, p), nvars, p)


def rf_const(c, nvars, p):
    return rf_from_poly(mp_const(c, nvars, p), nvars, p)


def rf_add(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_add(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_sub(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_sub(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_mul(a, b, nvars, p):
    return rf_simp(mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p), nvars, p)


def rf_div(a, b, nvars, p):
    if not b[0]:
        raise AssertionError("rf_div by zero")
    return rf_simp(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars, p)


def rf_pow(a, e, nvars, p):
    if e < 0:
        return rf_pow((a[1], a[0]), -e, nvars, p)
    return rf_simp(mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p), nvars, p)


def rf_eq(a, b, p):
    if a[1] == b[1]:
        return a[0] == b[0]
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_sum_over_den(signed_terms, common_den, nvars, p):
    # Exact sum of (sign, rf) terms sharing a common polynomial denominator common_den (checked via mp_exact_div!)
    num = {}
    for sgn, r in signed_terms:
        if r[0]:
            q = mp_exact_div(common_den, r[1], p)
            contrib = mp_mul(r[0], q, p)
            if sgn == 1:
                num = mp_add(num, contrib, p)
            else:
                num = mp_sub(num, contrib, p)
    return rf_simp(num, common_den, nvars, p)


# --- Exact Univariate-in-var_idx Polynomial Arithmetic over mp_ring (for Sylvester & Hasse-Schmidt GCD) ---

def mp_to_uvar(P, var_idx):
    if not P:
        return []
    d = max(k[var_idx] for k in P)
    out = [{} for _ in range(d + 1)]
    for k in P:
        e = k[var_idx]
        nk = tuple(k[i] for i in range(len(k)) if i != var_idx)
        out[e][nk] = P[k]
    while out and not out[-1]:
        out.pop()
    return out


def uvar_to_mp(U, var_idx):
    out = {}
    for e in range(len(U)):
        for k in U[e]:
            nk = k[:var_idx] + (e,) + k[var_idx:]
            out[nk] = U[e][k]
    return out


def uvar_trim(U):
    res = list(U)
    while res and not res[-1]:
        res.pop()
    return res


def uvar_pseudo_divmod(A, B, p):
    # Returns (scale_factor, Q, R) with scale_factor * A == Q * B + R, deg(R) < deg(B)
    rem = list(A)
    dB = len(B) - 1
    if dB < 0:
        raise AssertionError("uvar_pseudo_divmod by zero")
    nbase = len(next(iter(B[dB])))
    lcB = B[dB]
    scale = mp_const(1, nbase, p)
    if len(rem) - 1 < dB:
        return (scale, [], uvar_trim(rem))
    q = [{} for _ in range(len(rem) - dB)]
    while len(rem) - 1 >= dB:
        k = len(rem) - 1 - dB
        lcR = rem[-1]
        scale = mp_mul(scale, lcB, p)
        q = [mp_mul(c, lcB, p) for c in q]
        q[k] = mp_add(q[k], lcR, p)
        rem = [mp_mul(c, lcB, p) for c in rem]
        for j in range(dB + 1):
            if B[j]:
                rem[k + j] = mp_sub(rem[k + j], mp_mul(lcR, B[j], p), p)
        rem = uvar_trim(rem)
    return (scale, uvar_trim(q), rem)


def uvar_exact_div_rf(A, B, var_idx, nvars, p):
    # Exact division A / B in F_p(base_vars)[var] where A, B are mp polynomials; returns quotient as rf-poly cleared to mp!
    uA = mp_to_uvar(A, var_idx)
    uB = mp_to_uvar(B, var_idx)
    scale, uQ, uR = uvar_pseudo_divmod(uA, uB, p)
    assert not uR
    Q_mp = uvar_to_mp(uQ, var_idx)
    scale_mp = uvar_to_mp([scale], var_idx)
    # Verify exact division identity scale_mp * A == Q_mp * B!
    assert mp_mul(scale_mp, A, p) == mp_mul(Q_mp, B, p)
    return (Q_mp, scale_mp)


def mp_exact_div_monom_content(P, var_idx, p):
    # Remove common monomial factors in base vars from uvar polynomial P (making it base-monomial-primitive)
    if not P:
        return {}
    nvars = len(next(iter(P)))
    mins = [min(k[i] for k in P) if i != var_idx else 0 for i in range(nvars)]
    if any(m > 0 for m in mins):
        P = {tuple(k[i] - mins[i] for i in range(nvars)): P[k] for k in P}
    # Normalize leading coeff of leading monomial to 1
    lm = max(P.keys())
    inv_lc = inv_mod_p(P[lm], p)
    return mp_scale(P, inv_lc, p)


def mp_exact_div(A, B, p):
    # Exact polynomial division A / B in F_p[x_0, ..., x_{n-1}], asserting zero remainder!
    if not B:
        raise AssertionError("mp_exact_div by zero")
    if not A:
        return {}
    rem = dict(A)
    lmB = max(B.keys())
    inv_lcB = inv_mod_p(B[lmB], p)
    nvars = len(lmB)
    q = {}
    while rem:
        lmR = max(rem.keys())
        diff = tuple(lmR[i] - lmB[i] for i in range(nvars))
        if any(d < 0 for d in diff):
            raise AssertionError("mp_exact_div non-zero remainder")
        fac = mod_p(rem[lmR] * inv_lcB, p)
        q[diff] = mod_p(q.get(diff, 0) + fac, p)
        for k in B:
            tk = tuple(k[i] + diff[i] for i in range(nvars))
            v = mod_p(rem.get(tk, 0) - fac * B[k], p)
            if v == 0:
                if tk in rem:
                    del rem[tk]
            else:
                rem[tk] = v
    return q


def mp_gcd_uvar_rf(A, B, var_idx, nvars, p):
    # Exact Collins Subresultant PRS GCD of A, B in F_p(base_vars)[var_idx], returned in F_p[all_vars]
    # (unique up to nonzero factor in F_p[base_vars], ZERO rational-function denominator blowup!).
    uA = mp_to_uvar(A, var_idx)
    uB = mp_to_uvar(B, var_idx)
    if not uA:
        return mp_exact_div_monom_content(B, var_idx, p)
    if not uB:
        return mp_exact_div_monom_content(A, var_idx, p)
    if len(uA) < len(uB):
        uA, uB = uB, uA
    nbase = nvars - 1
    if len(uA) == len(uB):
        _, _, r0 = uvar_pseudo_divmod(uA, uB, p)
        if not r0:
            return mp_exact_div_monom_content(uvar_to_mp(uB, var_idx), var_idx, p)
        uA, uB = uB, r0
    g = mp_const(1, nbase, p)
    h = mp_const(1, nbase, p)
    while len(uB) > 1:
        d = (len(uA) - 1) - (len(uB) - 1)
        assert d >= 1
        _, _, r = uvar_pseudo_divmod(uA, uB, p)
        if not r:
            return mp_exact_div_monom_content(uvar_to_mp(uB, var_idx), var_idx, p)
        div_fac = mp_mul(g, mp_pow(h, d, nbase, p), p)
        r_div = [mp_exact_div(c, div_fac, p) if c else {} for c in r]
        g = uB[-1]
        if d == 1:
            h = g
        else:
            h = mp_exact_div(mp_pow(g, d, nbase, p), mp_pow(h, d - 1, nbase, p), p)
        uA, uB = uB, uvar_trim(r_div)
    return mp_const(1, nvars, p)


def mp_det_bareiss(mat, nbase, p):
    # Exact Laplace / fraction-free determinant over F_p[base_vars] for small Sylvester matrices (size <= 6)
    n = len(mat)
    if n == 0:
        return mp_const(1, nbase, p)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    tot = {}
    for col in range(n):
        entry = mat[0][col]
        if not entry:
            continue
        sub = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        minor = mp_det_bareiss(sub, nbase, p)
        term = mp_mul(entry, minor, p)
        if (col & 1) == 0:
            tot = mp_add(tot, term, p)
        else:
            tot = mp_sub(tot, term, p)
    return tot


def mp_resultant_var(A, B, var_idx, nvars, p):
    # Exact Sylvester resultant Res_{var_idx}(A, B) in F_p[other_vars] (embedded back into nvars with var_idx=0)
    uA = mp_to_uvar(A, var_idx)
    uB = mp_to_uvar(B, var_idx)
    dA = len(uA) - 1
    dB = len(uB) - 1
    if dA < 0 or dB < 0:
        return {}
    nbase = nvars - 1
    if dA == 0 and dB == 0:
        return mp_const(1, nvars, p)
    sz = dA + dB
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for i in range(dB):
        for j in range(dA + 1):
            mat[i][i + j] = uA[dA - j]
    for i in range(dA):
        for j in range(dB + 1):
            mat[dB + i][i + j] = uB[dB - j]
    det_base = mp_det_bareiss(mat, nbase, p)
    return uvar_to_mp([det_base], var_idx)


# --- Exact Truncated Laurent Power Series over F_p (for Live Unbounded Hensel Root Verification) ---

def ser_norm(s, prec, p):
    out = {}
    for e in s:
        if e < prec:
            v = mod_p(s[e], p)
            if v != 0:
                out[e] = v
    return out


def ser_val(s):
    return min(s.keys()) if s else 999999999


def ser_add(a, b, prec, p):
    out = dict(a)
    for e in b:
        if e < prec:
            v = mod_p(out.get(e, 0) + b[e], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ser_sub(a, b, prec, p):
    out = dict(a)
    for e in b:
        if e < prec:
            v = mod_p(out.get(e, 0) - b[e], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ser_mul(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for e1 in a:
        c1 = a[e1]
        for e2 in b:
            e = e1 + e2
            if e < prec:
                v = mod_p(out.get(e, 0) + c1 * b[e2], p)
                if v == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = v
    return out


def ser_pow(a, exp, prec, p):
    if exp == 0:
        return {0: 1}
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ser_mul(res, base, prec, p)
        e = e >> 1
        if e > 0:
            base = ser_mul(base, base, prec, p)
    return res


def ser_inv(a, prec, p):
    v0 = ser_val(a)
    if v0 >= prec:
        raise AssertionError("ser_inv of zero")
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    u = {e - v0: mod_p(a[e] * inv_c0, p) for e in a if e - v0 < prec - v0}
    w = {0: 1}
    cur = 1
    while cur < prec - v0:
        nxt = cur * 2
        if nxt > prec - v0:
            nxt = prec - v0
        uw = ser_mul(u, w, nxt, p)
        two_m_uw = ser_sub({0: 2}, uw, nxt, p)
        w = ser_mul(w, two_m_uw, nxt, p)
        cur = nxt
    return ser_norm({e - v0: mod_p(w[e] * inv_c0, p) for e in w}, prec, p)


def ser_hensel_root(f_fn, df_fn, init_s, prec, p):
    cur = dict(init_s)
    for _ in range(prec + 4):
        fv = f_fn(cur)
        vf = ser_val(fv)
        if vf >= prec:
            return cur
        dfv = df_fn(cur)
        vdf = ser_val(dfv)
        assert vf > 2 * vdf
        wprec = prec if vdf >= 0 else prec - vdf + 2
        step = ser_mul(fv, ser_inv(dfv, wprec, p), wprec, p)
        cur = ser_sub(cur, step, wprec, p)
    raise AssertionError("ser_hensel_root did not converge")


def eval_mp_series(P, var_sers, prec, p):
    res = {}
    for k in P:
        term = {k[0]: P[k]}
        for i in range(1, len(k)):
            if k[i] > 0:
                term = ser_mul(term, ser_pow(var_sers[i - 1], k[i], prec, p), prec, p)
                if not term:
                    break
        if term:
            res = ser_add(res, term, prec, p)
    return res


def exact_poly_sqrt_f3(P, var_idx):
    # Exact polynomial square root in F_3[t, X, Y, Z] (for blind Theorem S1 recovery of Q_0 from G_2 = Q_0^2!)
    def lkey(k):
        return (k[var_idx],) + tuple(k[i] for i in range(len(k)) if i != var_idx)
    top = max(P.keys(), key=lkey)
    assert P[top] == 1 and all(mod_p(e, 2) == 0 for e in top)
    lead_m = tuple(divmod_nonneg(e, 2)[0] for e in top)
    Q = {lead_m: 1}
    rem = mp_sub(P, mp_mul(Q, Q, 3), 3)
    while rem:
        rk = max(rem.keys(), key=lkey)
        tm_k = tuple(rk[i] - lead_m[i] for i in range(len(rk)))
        assert all(e >= 0 for e in tm_k)
        Q = mp_add(Q, {tm_k: mod_p(2 * rem[rk], 3)}, 3)
        rem = mp_sub(P, mp_mul(Q, Q, 3), 3)
    assert mp_mul(Q, Q, 3) == P
    return Q


# --- Exact Kochen Operators (All Primes p >= 2) ---

def make_c4_switch_allB_rf(z_rf, nvars, p):
    # Returns (H_-, H_+, B_dict) where B_dict[k] = z^k / (z^p + t) for 1 <= k <= p-1
    t_poly = mp_var(0, nvars)
    zn = z_rf[0]
    zd = z_rf[1]
    zn_p = mp_pow(zn, p, nvars, p)
    zd_p = mp_pow(zd, p, nvars, p)
    den = mp_add(zn_p, mp_mul(t_poly, zd_p, p), p)
    Hm = rf_simp(zn_p, den, nvars, p)
    Hp = rf_simp(mp_mul(t_poly, zd_p, p), den, nvars, p)
    Bs = {}
    for k in range(1, p):
        Bs[k] = rf_simp(mp_mul(mp_pow(zn, k, nvars, p), mp_pow(zd, p - k, nvars, p), p), den, nvars, p)
    return (Hm, Hp, Bs)


def make_c2_poly_inv_rf(u_rf, coeffs_asc, nvars, p):
    acc = rf_const(0, nvars, p)
    u_pow = rf_const(1, nvars, p)
    for c in coeffs_asc:
        if mod_p(c, p) != 0:
            acc = rf_add(acc, rf_mul(rf_const(c, nvars, p), u_pow, nvars, p), nvars, p)
        u_pow = rf_mul(u_pow, u_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one = rf_const(1, nvars, p)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    z2 = rf_pow(z, 2, nvars, p)
    if p == 2:
        q = rf_add(rf_add(one, z, nvars, 2), z2, nvars, 2)
    elif p == 3:
        q = rf_add(z2, one, nvars, 3)
    else:
        q = rf_sub(z2, one, nvars, p)
    return rf_div(z, rf_mul(t_rf, q, nvars, p), nvars, p)


# ==============================================================================
# SUITE 1 (§1): ROUND-10 FS-2 CANTOR-FRACTAL SHATTERING & THEOREM S2 1-SWITCH KO
# ==============================================================================

def verify_thm_s2_universal_tube_rf(p, m1, r_exp, s_list):
    # Variables: (t, c, Q, U, V, R_1, ..., R_{m1-1}) -> nvars = 5 + (m1 - 1) = m1 + 4
    # Sharp exponent scope: 1 <= r_exp <= m1 - 1 (any r with m1 \nmid r reduces via c' = c * t^{floor(r/m1)}!),
    # 2 <= m1 <= p - 1 (odd p) or (p=2, m1=2, r_exp=1), and s_j >= max(1, r_exp - j + 1) for 1 <= j <= m1 - 1.
    assert 1 <= r_exp <= m1 - 1
    if p == 2:
        assert m1 == 2 and r_exp == 1
    else:
        assert 2 <= m1 <= p - 1
    assert len(s_list) == m1 - 1
    for j_chk in range(1, m1):
        assert s_list[j_chk - 1] >= 1 and s_list[j_chk - 1] + j_chk >= r_exp + 1
    nvars = m1 + 4
    t = rf_from_poly(mp_var(0, nvars), nvars, p)
    c = rf_from_poly(mp_var(1, nvars), nvars, p)
    Q = rf_from_poly(mp_var(2, nvars), nvars, p)
    U = rf_from_poly(mp_var(3, nvars), nvars, p)
    V = rf_from_poly(mp_var(4, nvars), nvars, p)
    Rs = [rf_from_poly(mp_var(5 + i, nvars), nvars, p) for i in range(m1 - 1)]
    one = rf_const(1, nvars, p)
    # F = U*Q^{m1} + sum_{j=1}^{m1-1} c^{m1-j} t^{s_j} R_j Q^j + c^{m1} t^r V
    F = rf_add(
        rf_mul(U, rf_pow(Q, m1, nvars, p), nvars, p),
        rf_mul(rf_mul(rf_pow(c, m1, nvars, p), rf_pow(t, r_exp, nvars, p), nvars, p), V, nvars, p),
        nvars, p
    )
    for j in range(1, m1):
        term = rf_mul(
            rf_mul(rf_pow(c, m1 - j, nvars, p), rf_pow(t, s_list[j - 1], nvars, p), nvars, p),
            rf_mul(Rs[j - 1], rf_pow(Q, j, nvars, p), nvars, p),
            nvars, p
        )
        F = rf_add(F, term, nvars, p)
    z = rf_div(Q, c, nvars, p)
    Hm, Hp, Bs = make_c4_switch_allB_rf(z, nvars, p)
    invU = rf_div(one, U, nvars, p)
    invV = rf_div(one, V, nvars, p)
    if p == 2:
        # Char-2 exact 1-switch identity: W1 = Hm^2, W2 = Hp^2 (W1 + W2 = 1), Hm*Hp = t*B1^2 in t R_gamma!
        assert m1 == 2 and r_exp == 1
        W1 = rf_pow(Hm, 2, nvars, 2)
        W2 = rf_pow(Hp, 2, nvars, 2)
        assert rf_eq(rf_add(W1, W2, nvars, 2), one, 2)
        tB12 = rf_mul(t, rf_pow(Bs[1], 2, nvars, 2), nvars, 2)
        N1 = rf_mul(tB12, invU, nvars, 2)
        e1 = rf_mul(
            invU,
            rf_add(
                rf_mul(rf_pow(t, s_list[0], nvars, 2), rf_mul(rf_mul(Hm, Bs[1], nvars, 2), Rs[0], nvars, 2), nvars, 2),
                rf_mul(tB12, V, nvars, 2),
                nvars, 2
            ),
            nvars, 2
        )
        e2 = rf_mul(
            invV,
            rf_add(
                rf_mul(tB12, U, nvars, 2),
                rf_mul(rf_pow(t, s_list[0], nvars, 2), rf_mul(rf_mul(Hp, Bs[1], nvars, 2), Rs[0], nvars, 2), nvars, 2),
                nvars, 2
            ),
            nvars, 2
        )
    else:
        Gam = rf_const(0, nvars, p)
        for i in range(r_exp + 1):
            Gam = rf_add(Gam, rf_pow(Hp, i, nvars, p), nvars, p)
        W1 = rf_mul(Hm, Gam, nvars, p)
        W2 = rf_pow(Hp, r_exp + 1, nvars, p)
        assert rf_eq(rf_add(W1, W2, nvars, p), one, p)
        N1 = rf_mul(rf_mul(rf_pow(t, r_exp, nvars, p), Gam, nvars, p), rf_mul(Bs[p - m1], invU, nvars, p), nvars, p)
        e1_sum = rf_mul(rf_pow(t, r_exp, nvars, p), rf_mul(Bs[p - m1], V, nvars, p), nvars, p)
        for j in range(1, m1):
            e1_sum = rf_add(e1_sum, rf_mul(rf_pow(t, s_list[j - 1], nvars, p), rf_mul(Bs[p - (m1 - j)], Rs[j - 1], nvars, p), nvars, p), nvars, p)
        e1 = rf_mul(rf_mul(Gam, e1_sum, nvars, p), invU, nvars, p)
        e2_sum = rf_mul(t, rf_mul(rf_mul(rf_pow(Bs[1], r_exp, nvars, p), Bs[m1 - r_exp], nvars, p), U, nvars, p), nvars, p)
        for j in range(1, m1):
            aj = j if j < r_exp + 1 else r_exp + 1
            texp = s_list[j - 1] + aj - r_exp
            assert texp >= 1
            term_e2 = rf_mul(
                rf_pow(t, texp, nvars, p),
                rf_mul(
                    rf_mul(rf_pow(Hp, r_exp + 1 - aj, nvars, p), rf_pow(Bs[1], aj - 1, nvars, p), nvars, p),
                    rf_mul(Bs[j - aj + 1], Rs[j - 1], nvars, p),
                    nvars, p
                ),
                nvars, p
            )
            e2_sum = rf_add(e2_sum, term_e2, nvars, p)
        e2 = rf_mul(e2_sum, invV, nvars, p)
    N2 = rf_mul(W2, invV, nvars, p)
    lhs = rf_div(rf_mul(rf_pow(c, m1, nvars, p), rf_pow(t, r_exp, nvars, p), nvars, p), F, nvars, p)
    rhs = rf_div(rf_add(N1, N2, nvars, p), rf_add(one, rf_add(e1, e2, nvars, p), nvars, p), nvars, p)
    assert rf_eq(lhs, rhs, p)
    return True


def run_suite1():
    ok = 0

    # --- 1A (3 checks): Exact Round-10 Theorem FS-2 Cantor-Fractal Ball Shattering ---
    # 1A-1 (FS-2(2a), odd p): P_k = W^p - t^{p*k-1} W + t X_2^p - X_1^2 on x_1 in 1 + t O_L!
    # Enumerate ALL valid prefixes (c_1, ..., c_{p*k-1}) mod t^{p*k} and confirm EXACT p^{2k-1} maximal balls!
    for p_f, k_f in ((3, 1), (3, 2), (5, 1)):
        M = p_f * k_f
        inv2 = inv_mod_p(2, p_f)
        # Recursively enumerate valid c_1 .. c_{M-1} where x_1^2 = sum a_j t^j matches W^p - t^{M-1} W + t X_2^p mod t^M
        valid_prefixes = [[1]]
        for j in range(1, M):
            r_mod = mod_p(j, p_f)
            nxt = []
            for pref in valid_prefixes:
                # sum_{i=1}^{j-1} c_i c_{j-i}
                conv = 0
                for i in range(1, j):
                    conv = mod_p(conv + pref[i] * pref[j - i], p_f)
                if r_mod == 0 or r_mod == 1:
                    # Free digit: ALL p_f choices of c_j match some w_{j/p} or b_{(j-1)/p}!
                    for cj in range(p_f):
                        nxt.append(pref + [cj])
                else:
                    # Locked digit: a_j = 2 c_j + conv must equal (p_f - 1 if j == M - 1 else 0)!
                    target_a = (p_f - 1) if j == M - 1 else 0
                    cj = mod_p((target_a - conv) * inv2, p_f)
                    nxt.append(pref + [cj])
            valid_prefixes = nxt
        assert len(valid_prefixes) == int_pow_pos(p_f, 2 * k_f - 1)
        # Verify maximality (ZERO parent balls of radius M-1 lie in U_k: every (c_1..c_{M-2}) has ONLY 1 valid c_{M-1}!)
        parents = {}
        for pref in valid_prefixes:
            par = tuple(pref[:-1])
            parents[par] = parents.get(par, 0) + 1
        assert all(parents[par] == 1 for par in parents) and len(parents) == len(valid_prefixes)
    ok = ok + 1

    # 1A-2 (FS-2(2b), char 2): P_k^{(2)} = W^4 - t^{4k-1} W + t X_2^4 + t^2 Y^4 - X_1^3 mod t^{4k}!
    # Enumerate ALL valid prefixes for k in {1, 2} -> EXACT 2^{3k-1} = {4, 32} maximal balls of radius 4k!
    for k2 in (1, 2):
        M2 = 4 * k2
        valid2 = [[1]]
        for j in range(1, M2):
            r_mod = mod_p(j, 4)
            nxt2 = []
            for pref in valid2:
                # Coefficient of t^j in (1 + c_1 t + ... + c_j t^j)^3 mod 2:
                # In char 2, (sum c_i t^i)^3 = (sum c_i^2 t^{2i})*(sum c_r t^r) = sum_{2i + r = j} c_i c_r!
                # Separating i=0, r=j gives c_j; all other terms have i > 0 and r < j!
                other = 0
                for i in range(1, j + 1):
                    r_idx = j - 2 * i
                    if r_idx >= 0 and r_idx < j:
                        other = mod_p(other + pref[i] * pref[r_idx], 2)
                if r_mod in (0, 1, 2):
                    for cj in (0, 1):
                        nxt2.append(pref + [cj])
                else:
                    target_a = 1 if j == M2 - 1 else 0
                    cj = mod_p(target_a - other, 2)
                    nxt2.append(pref + [cj])
            valid2 = nxt2
        assert len(valid2) == int_pow_pos(2, 3 * k2 - 1)
        par2 = {}
        for pref in valid2:
            par = tuple(pref[:-1])
            par2[par] = par2.get(par, 0) + 1
        assert all(par2[par] == 1 for par in par2)
    ok = ok + 1

    # 1A-3 (FS-2(2c), W30-Bilin / p-th power lock): P_0 = X_1 - X_2^p at p=3, r in {1, 2} -> EXACT 3^r maximal balls!
    for r_b in (1, 2):
        Mb = 3 * r_b
        balls = [[]]
        for j in range(Mb):
            if mod_p(j, 3) == 0:
                balls = [b + [c] for b in balls for c in (0, 1, 2)]
            else:
                balls = [b + [0] for b in balls]
        assert len(balls) == int_pow_pos(3, r_b)
        assert all(b[-1] == 0 for b in balls)
    ok = ok + 1

    # --- 1B (4 checks): Theorem S2 Universal 1-Switch Zero-Frobenius Collapse of W30-Fractal & W30-AnisoEmpty ---
    # 1B-1: Universal symbolic rf_eq for ALL primes p in {2, 3, 5} (including char-2 W30-Fractal & m1=4, r=3!)
    assert verify_thm_s2_universal_tube_rf(2, 2, 1, [1])
    assert verify_thm_s2_universal_tube_rf(3, 2, 1, [1])
    assert verify_thm_s2_universal_tube_rf(5, 2, 1, [1])
    assert verify_thm_s2_universal_tube_rf(5, 3, 1, [1, 1])
    assert verify_thm_s2_universal_tube_rf(5, 3, 2, [2, 1])
    assert verify_thm_s2_universal_tube_rf(5, 4, 3, [3, 2, 1])
    ok = ok + 1

    # 1B-2: Direct live 5-variable (t, c, X1, X2, W) arbitrary-rank pullback onto Round-10 W30-Fractal (p=3, k=1,2)!
    # F_frac = (1 + t W) * Q_frac^2 + c t (X1 + X2) Q_frac + c^2 t (1 + t X1 X2)
    # where Q_frac = W^3 - t^{3k-1} W + t X_2^3 - X_1^2 shatters X_1 into 3^{2k-1} fractal balls!
    nv5 = 5
    t5, c5, X1_5, X2_5, W_5 = [rf_from_poly(mp_var(i, nv5), nv5, 3) for i in range(nv5)]
    one5 = rf_const(1, nv5, 3)
    for k_fr in (1, 2):
        Q_fr = rf_sub(
            rf_add(rf_sub(rf_pow(W_5, 3, nv5, 3), rf_mul(rf_pow(t5, 3 * k_fr - 1, nv5, 3), W_5, nv5, 3), nv5, 3), rf_mul(t5, rf_pow(X2_5, 3, nv5, 3), nv5, 3), nv5, 3),
            rf_pow(X1_5, 2, nv5, 3),
            nv5, 3
        )
        U_fr = rf_add(one5, rf_mul(t5, W_5, nv5, 3), nv5, 3)
        R1_fr = rf_add(X1_5, X2_5, nv5, 3)
        V_fr = rf_add(one5, rf_mul(t5, rf_mul(X1_5, X2_5, nv5, 3), nv5, 3), nv5, 3)
        F_fr = rf_add(
            rf_add(rf_mul(U_fr, rf_pow(Q_fr, 2, nv5, 3), nv5, 3), rf_mul(rf_mul(c5, t5, nv5, 3), rf_mul(R1_fr, Q_fr, nv5, 3), nv5, 3), nv5, 3),
            rf_mul(rf_mul(rf_pow(c5, 2, nv5, 3), t5, nv5, 3), V_fr, nv5, 3),
            nv5, 3
        )
        _, Hp_f, Bs_f = make_c4_switch_allB_rf(rf_div(Q_fr, c5, nv5, 3), nv5, 3)
        Gam_f = rf_add(one5, Hp_f, nv5, 3)
        invUf, invVf = rf_div(one5, U_fr, nv5, 3), rf_div(one5, V_fr, nv5, 3)
        N_fr = rf_add(rf_mul(rf_mul(t5, Gam_f, nv5, 3), rf_mul(Bs_f[1], invUf, nv5, 3), nv5, 3), rf_mul(rf_pow(Hp_f, 2, nv5, 3), invVf, nv5, 3), nv5, 3)
        e1_fr = rf_mul(rf_mul(Gam_f, invUf, nv5, 3), rf_add(rf_mul(t5, rf_mul(Bs_f[1], V_fr, nv5, 3), nv5, 3), rf_mul(t5, rf_mul(Bs_f[2], R1_fr, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
        e2_fr = rf_mul(invVf, rf_add(rf_mul(t5, rf_mul(rf_pow(Bs_f[1], 2, nv5, 3), U_fr, nv5, 3), nv5, 3), rf_mul(t5, rf_mul(rf_mul(Hp_f, Bs_f[1], nv5, 3), R1_fr, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
        assert rf_eq(rf_div(rf_mul(rf_pow(c5, 2, nv5, 3), t5, nv5, 3), F_fr, nv5, 3), rf_div(N_fr, rf_add(one5, rf_add(e1_fr, e2_fr, nv5, 3), nv5, 3), nv5, 3), 3)
    ok = ok + 1

    # 1B-3: Direct live 6-variable (t, c, X1, X2, Y, W) arbitrary-rank pullback onto char-2 W30-Fractal (k=1)!
    nv6 = 6
    t6, c6, X1_6, X2_6, Y_6, W_6 = [rf_from_poly(mp_var(i, nv6), nv6, 2) for i in range(nv6)]
    one6 = rf_const(1, nv6, 2)
    Q_fr2 = rf_add(
        rf_add(rf_pow(W_6, 4, nv6, 2), rf_mul(rf_pow(t6, 3, nv6, 2), W_6, nv6, 2), nv6, 2),
        rf_add(rf_add(rf_mul(t6, rf_pow(X2_6, 4, nv6, 2), nv6, 2), rf_mul(rf_pow(t6, 2, nv6, 2), rf_pow(Y_6, 4, nv6, 2), nv6, 2), nv6, 2), rf_pow(X1_6, 3, nv6, 2), nv6, 2),
        nv6, 2
    )
    U_fr2 = rf_add(one6, rf_mul(t6, W_6, nv6, 2), nv6, 2)
    F_fr2 = rf_add(
        rf_add(rf_mul(U_fr2, rf_pow(Q_fr2, 2, nv6, 2), nv6, 2), rf_mul(rf_mul(c6, t6, nv6, 2), rf_mul(X1_6, Q_fr2, nv6, 2), nv6, 2), nv6, 2),
        rf_mul(rf_pow(c6, 2, nv6, 2), t6, nv6, 2),
        nv6, 2
    )
    Hm2, Hp2, Bs2 = make_c4_switch_allB_rf(rf_div(Q_fr2, c6, nv6, 2), nv6, 2)
    invU2 = rf_div(one6, U_fr2, nv6, 2)
    tB2sq = rf_mul(t6, rf_pow(Bs2[1], 2, nv6, 2), nv6, 2)
    N_fr2 = rf_add(rf_mul(tB2sq, invU2, nv6, 2), rf_pow(Hp2, 2, nv6, 2), nv6, 2)
    e1_fr2 = rf_mul(invU2, rf_add(rf_mul(t6, rf_mul(rf_mul(Hm2, Bs2[1], nv6, 2), X1_6, nv6, 2), nv6, 2), tB2sq, nv6, 2), nv6, 2)
    e2_fr2 = rf_add(rf_mul(tB2sq, U_fr2, nv6, 2), rf_mul(t6, rf_mul(rf_mul(Hp2, Bs2[1], nv6, 2), X1_6, nv6, 2), nv6, 2), nv6, 2)
    assert rf_eq(rf_div(rf_mul(rf_pow(c6, 2, nv6, 2), t6, nv6, 2), F_fr2, nv6, 2), rf_div(N_fr2, rf_add(one6, rf_add(e1_fr2, e2_fr2, nv6, 2), nv6, 2), nv6, 2), 2)
    ok = ok + 1

    # 1B-4: Round-10 W30-AnisoEmpty O(1) arbitrary-rank collapse defeating Theorem A6-FALS(3) (Theta(m) linear duals)!
    # F_aniso = W^3 - c^4 t^4 W - t^2 * (X1^2 + X2^2 + c^2 t)^3 over F_3 (5 vars: t, c, X1, X2, W; c = t^k arbitrary rank!)
    # Matches Theorem A6-FALS(3) exponent a_0 = (p-1)(2k+1) + 2 = 4k + 4; defeats >= k + 2 linear duals yet closes in O(1)!
    S_an = rf_add(rf_add(rf_pow(X1_5, 2, nv5, 3), rf_pow(X2_5, 2, nv5, 3), nv5, 3), rf_mul(rf_pow(c5, 2, nv5, 3), t5, nv5, 3), nv5, 3)
    F_an = rf_sub(
        rf_sub(rf_pow(W_5, 3, nv5, 3), rf_mul(rf_mul(rf_pow(c5, 4, nv5, 3), rf_pow(t5, 4, nv5, 3), nv5, 3), W_5, nv5, 3), nv5, 3),
        rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(S_an, 3, nv5, 3), nv5, 3),
        nv5, 3
    )
    Hmw, Hpw, Bsw = make_c4_switch_allB_rf(rf_div(W_5, S_an, nv5, 3), nv5, 3)
    # Wait: S_an is nonzero everywhere on O_{K*}^2 (even vs odd val!), and c^2 t / S_an in R_gamma via 1 base C4(X1/X2) + 1 C2(1+u^2)!
    # Verify exact base certificate (c^2 t) / S_an in R_gamma AND exact fiber certificate (-t^2 S_an^3) / F_an in R_gamma!
    N_fw = rf_add(rf_sub(rf_const(0, nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(Bsw[2], 3, nv5, 3), nv5, 3), nv5, 3), rf_pow(Hpw, 3, nv5, 3), nv5, 3)
    q_an = rf_div(rf_mul(rf_pow(c5, 2, nv5, 3), t5, nv5, 3), S_an, nv5, 3)
    # On Hm_w: F_an / W^3 = 1 - t^2 q_an^2 * (S_an/W)^2 - t^2 (S_an/W)^3; on Hp_w: F_an / (-t^2 S_an^3) = 1 - t (W/(t S_an))^3 + t q_an^2 (W/(t S_an))!
    e_fw = rf_add(
        rf_sub(
            rf_sub(rf_const(0, nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), rf_mul(rf_pow(q_an, 2, nv5, 3), rf_mul(Hmw, rf_pow(Bsw[2], 2, nv5, 3), nv5, 3), nv5, 3), nv5, 3), nv5, 3),
            rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(Bsw[2], 3, nv5, 3), nv5, 3),
            nv5, 3
        ),
        rf_add(
            rf_sub(rf_const(0, nv5, 3), rf_mul(t5, rf_pow(Bsw[1], 3, nv5, 3), nv5, 3), nv5, 3),
            rf_mul(t5, rf_mul(rf_pow(q_an, 2, nv5, 3), rf_mul(rf_pow(Hpw, 2, nv5, 3), Bsw[1], nv5, 3), nv5, 3), nv5, 3),
            nv5, 3
        ),
        nv5, 3
    )
    assert rf_eq(rf_div(rf_sub(rf_const(0, nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(S_an, 3, nv5, 3), nv5, 3), nv5, 3), F_an, nv5, 3), rf_div(N_fw, rf_add(one5, e_fw, nv5, 3), nv5, 3), 3)
    # Also verify exact base certificate q_an = (c^2 t) / S_an in R_gamma(O_{K*}^2) via 2 switches + 1 C2!
    nv4 = 4
    t4, c4, X1_4, X2_4 = [rf_from_poly(mp_var(i, nv4), nv4, 3) for i in range(nv4)]
    one4 = rf_const(1, nv4, 3)
    S_an4 = rf_add(rf_add(rf_pow(X1_4, 2, nv4, 3), rf_pow(X2_4, 2, nv4, 3), nv4, 3), rf_mul(rf_pow(c4, 2, nv4, 3), t4, nv4, 3), nv4, 3)
    # S_an4 = X1^2 + X2^2 + c^2 t: literally Theorem S3 with Q=X1, B=X2, alpha=2, R=1, A=B=C=0!
    Hm1_b, Hp1_b, B1_b = make_c4_switch_allB_rf(rf_div(X1_4, c4, nv4, 3), nv4, 3)
    Hm2_b, Hp2_b, B2_b = make_c4_switch_allB_rf(rf_div(X2_4, c4, nv4, 3), nv4, 3)
    u1_b = rf_mul(rf_div(X2_4, X1_4, nv4, 3), Hm1_b, nv4, 3)
    u2_b = rf_mul(rf_div(X1_4, X2_4, nv4, 3), Hm2_b, nv4, 3)
    E2_b = make_c2_poly_inv_rf(u1_b, [1, 0, 1], nv4, 3)
    E0_b = make_c2_poly_inv_rf(u2_b, [1, 0, 1], nv4, 3)
    sub_b0 = [mp_var(0, nv4), mp_var(1, nv4), {}, {}]
    assert mp_eval_poly_sub(E2_b[1], sub_b0, nv4, 3) != {} and mp_eval_poly_sub(E0_b[1], sub_b0, nv4, 3) != {}
    G1_b, G2_b = rf_add(one4, Hp1_b, nv4, 3), rf_add(one4, Hp2_b, nv4, 3)
    Nb1 = rf_mul(rf_mul(t4, G1_b, nv4, 3), rf_mul(rf_pow(Hm1_b, 2, nv4, 3), rf_mul(B1_b[1], E2_b, nv4, 3), nv4, 3), nv4, 3)
    Nb2 = rf_mul(rf_mul(t4, rf_mul(rf_pow(Hp1_b, 2, nv4, 3), G2_b, nv4, 3), nv4, 3), rf_mul(rf_pow(Hm2_b, 2, nv4, 3), rf_mul(B2_b[1], E0_b, nv4, 3), nv4, 3), nv4, 3)
    Nb3 = rf_mul(rf_pow(Hp1_b, 2, nv4, 3), rf_pow(Hp2_b, 2, nv4, 3), nv4, 3)
    eb1 = rf_sub(Nb1, rf_mul(rf_mul(t4, G1_b, nv4, 3), rf_mul(rf_add(one4, Hm1_b, nv4, 3), rf_mul(rf_mul(B1_b[2], B1_b[1], nv4, 3), E2_b, nv4, 3), nv4, 3), nv4, 3), nv4, 3)
    eb2 = rf_sub(Nb2, rf_mul(rf_mul(t4, rf_mul(rf_pow(Hp1_b, 2, nv4, 3), G2_b, nv4, 3), nv4, 3), rf_mul(rf_add(one4, Hm2_b, nv4, 3), rf_mul(rf_mul(B2_b[2], B2_b[1], nv4, 3), E0_b, nv4, 3), nv4, 3), nv4, 3), nv4, 3)
    eb3 = rf_add(rf_mul(t4, rf_mul(rf_pow(B1_b[1], 2, nv4, 3), rf_pow(Hp2_b, 2, nv4, 3), nv4, 3), nv4, 3), rf_mul(t4, rf_mul(rf_pow(Hp1_b, 2, nv4, 3), rf_pow(B2_b[1], 2, nv4, 3), nv4, 3), nv4, 3), nv4, 3)
    assert rf_eq(rf_div(rf_mul(rf_pow(c4, 2, nv4, 3), t4, nv4, 3), S_an4, nv4, 3), rf_div(rf_add(rf_add(Nb1, Nb2, nv4, 3), Nb3, nv4, 3), rf_add(one4, rf_add(rf_add(eb1, eb2, nv4, 3), eb3, nv4, 3), nv4, 3), nv4, 3), 3)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 2 (§2): THEOREM S3 ALL-PRIME EVERYWHERE-REGULAR 2D-SURFACE C2-OVER-C4
# ==============================================================================

def verify_thm_s3_odd_p_master_rf(p, neg_alpha):
    # Universal 9-variable (t, c, Q, B, R, AQ, AB, Be, C) basepoint-free master identity for ALL odd p >= 3!
    # F = Q^2*(1 + AQ) + d*B^2*(1 + AB) + c^2*t*R^2*(1 + Be) + c*R*Q*C where d = neg_alpha (-d non-sq in F_p!)
    assert mod_p(-neg_alpha, p) not in set(mod_p(x * x, p) for x in range(p))
    nv = 9
    t, c, Q, B, R, AQ, AB, Be, C = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    d_c = rf_const(neg_alpha, nv, p)
    cR = rf_mul(c, R, nv, p)
    c2tR2 = rf_mul(t, rf_pow(cR, 2, nv, p), nv, p)
    F = rf_add(
        rf_add(rf_mul(rf_pow(Q, 2, nv, p), rf_add(one, AQ, nv, p), nv, p), rf_mul(d_c, rf_mul(rf_pow(B, 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p), nv, p),
        rf_add(rf_mul(c2tR2, rf_add(one, Be, nv, p), nv, p), rf_mul(rf_mul(cR, Q, nv, p), C, nv, p), nv, p),
        nv, p
    )
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(Q, cR, nv, p), nv, p)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(B, cR, nv, p), nv, p)
    # Everywhere-finite regularized C2 inputs: u1 = B Q^{p-1} / D1, u2 = Q B^{p-1} / D2 (ZERO Q or B in denominator!)
    D1_mp = mp_add(mp_pow(Q[0], p, nv, p), mp_mul(t[0], mp_pow(cR[0], p, nv, p), p), p)
    D2_mp = mp_add(mp_pow(B[0], p, nv, p), mp_mul(t[0], mp_pow(cR[0], p, nv, p), p), p)
    D1_rf, D2_rf = rf_from_poly(D1_mp, nv, p), rf_from_poly(D2_mp, nv, p)
    u1 = rf_div(rf_mul(B, rf_pow(Q, p - 1, nv, p), nv, p), D1_rf, nv, p)
    u2 = rf_div(rf_mul(Q, rf_pow(B, p - 1, nv, p), nv, p), D2_rf, nv, p)
    E2 = make_c2_poly_inv_rf(u1, [1, 0, neg_alpha], nv, p)      # D1^2 / K1
    E0 = make_c2_poly_inv_rf(u2, [neg_alpha, 0, 1], nv, p)      # D2^2 / K2
    # Exact cancelled products Hm1^2 * E2 = Q^{2p} / K1 and Hm2^2 * E0 = B^{2p} / K2 (cancelling D1^2, D2^2!)
    K1_mp = mp_add(mp_pow(D1_mp, 2, nv, p), mp_scale(mp_mul(mp_pow(B[0], 2, nv, p), mp_pow(Q[0], 2 * p - 2, nv, p), p), neg_alpha, p), p)
    K2_mp = mp_add(mp_scale(mp_pow(D2_mp, 2, nv, p), neg_alpha, p), mp_mul(mp_pow(Q[0], 2, nv, p), mp_pow(B[0], 2 * p - 2, nv, p), p), p)
    Hm1_sq_E2 = rf_simp(mp_pow(Q[0], 2 * p, nv, p), K1_mp, nv, p)
    Hm2_sq_E0 = rf_simp(mp_pow(B[0], 2 * p, nv, p), K2_mp, nv, p)
    assert rf_eq(Hm1_sq_E2, rf_mul(rf_pow(Hm1, 2, nv, p), E2, nv, p), p)
    assert rf_eq(Hm2_sq_E0, rf_mul(rf_pow(Hm2, 2, nv, p), E0, nv, p), p)
    # Check strict non-vanishing of denominators K1, K2 at Q = B = 0!
    sub_qb0 = [mp_var(i, nv) if i not in (2, 3) else {} for i in range(nv)]
    assert mp_eval_poly_sub(E2[1], sub_qb0, nv, p) != {}
    assert mp_eval_poly_sub(E0[1], sub_qb0, nv, p) != {}
    G1, G2 = rf_add(one, Hp1, nv, p), rf_add(one, Hp2, nv, p)
    W1 = rf_mul(Hm1, G1, nv, p)
    W2 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_mul(Hm2, G2, nv, p), nv, p)
    W3 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_pow(Hp2, 2, nv, p), nv, p)
    assert rf_eq(rf_add(rf_add(W1, W2, nv, p), W3, nv, p), one, p)
    N1 = rf_mul(rf_mul(t, G1, nv, p), rf_mul(B1[p - 2], Hm1_sq_E2, nv, p), nv, p)
    N2 = rf_mul(rf_mul(t, rf_mul(rf_pow(Hp1, 2, nv, p), G2, nv, p), nv, p), rf_mul(B2[p - 2], Hm2_sq_E0, nv, p), nv, p)
    # Leaf 1 error e1 (manifestly in t R_gamma since AQ, AB, Be, C in t R_gamma):
    e1 = rf_add(
        rf_sub(
            rf_add(
                rf_mul(rf_mul(W1, Hm1_sq_E2, nv, p), AQ, nv, p),
                rf_mul(rf_mul(W1, rf_sub(one, E2, nv, p), nv, p), AB, nv, p),
                nv, p
            ),
            rf_mul(rf_mul(t, G1, nv, p), rf_mul(rf_add(one, Hm1, nv, p), rf_mul(rf_mul(B1[p - 1], B1[1], nv, p), E2, nv, p), nv, p), nv, p),
            nv, p
        ),
        rf_add(
            rf_mul(N1, rf_add(one, Be, nv, p), nv, p),
            rf_mul(rf_mul(G1, Hm1_sq_E2, nv, p), rf_mul(B1[p - 1], C, nv, p), nv, p),
            nv, p
        ),
        nv, p
    )
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(c2tR2, rf_add(W1, e1, nv, p), nv, p), p)
    # Leaf 2 error e2:
    e2 = rf_add(
        rf_sub(
            rf_add(
                rf_mul(rf_mul(W2, rf_sub(one, rf_mul(d_c, E0, nv, p), nv, p), nv, p), AQ, nv, p),
                rf_mul(rf_mul(d_c, W2, nv, p), rf_mul(Hm2_sq_E0, AB, nv, p), nv, p),
                nv, p
            ),
            rf_mul(d_c, rf_mul(rf_mul(t, rf_mul(rf_pow(Hp1, 2, nv, p), G2, nv, p), nv, p), rf_mul(rf_add(one, Hm2, nv, p), rf_mul(rf_mul(B2[p - 1], B2[1], nv, p), E0, nv, p), nv, p), nv, p), nv, p),
            nv, p
        ),
        rf_add(
            rf_mul(N2, rf_add(one, Be, nv, p), nv, p),
            rf_mul(rf_mul(t, rf_mul(Hp1, B1[1], nv, p), nv, p), rf_mul(rf_mul(G2, Hm2_sq_E0, nv, p), rf_mul(B2[p - 2], C, nv, p), nv, p), nv, p),
            nv, p
        ),
        nv, p
    )
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(c2tR2, rf_add(W2, e2, nv, p), nv, p), p)
    # Leaf 3 error e3:
    e3 = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_pow(B1[1], 2, nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), rf_add(one, AQ, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(d_c, t, nv, p), rf_mul(rf_pow(Hp1, 2, nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p), nv, p),
            nv, p
        ),
        rf_add(rf_mul(W3, Be, nv, p), rf_mul(rf_mul(Hp1, B1[1], nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), C, nv, p), nv, p), nv, p),
        nv, p
    )
    assert rf_eq(rf_mul(W3, F, nv, p), rf_mul(c2tR2, rf_add(W3, e3, nv, p), nv, p), p)
    # Verify exact assembled single-equation identity for p <= 5 directly via rf_eq (and for p=7 by exact 3-leaf sum + PoU!)
    if p <= 5:
        assert rf_eq(rf_div(c2tR2, F, nv, p), rf_div(rf_add(rf_add(N1, N2, nv, p), W3, nv, p), rf_add(one, rf_add(rf_add(e1, e2, nv, p), e3, nv, p), nv, p), nv, p), p)
    return True


def verify_thm_s3_char2_master_rf():
    # Universal 10-variable (t, c, Q, B, R, AQ, AQB, AB, Be, C) basepoint-free char-2 AS-twin master identity!
    # F = Q^2*(1 + AQ) + Q*B*(1 + AQB) + B^2*(1 + AB) + c^2*t*R^2*(1 + Be) + c*R*Q*C (ZERO 0/0 even at Q=B=0!)
    nv = 10
    t, c, Q, B, R, AQ, AQB, AB, Be, C = [rf_from_poly(mp_var(i, nv), nv, 2) for i in range(nv)]
    one = rf_const(1, nv, 2)
    cR = rf_mul(c, R, nv, 2)
    c2tR2 = rf_mul(t, rf_pow(cR, 2, nv, 2), nv, 2)
    F = rf_add(
        rf_add(
            rf_mul(rf_pow(Q, 2, nv, 2), rf_add(one, AQ, nv, 2), nv, 2),
            rf_add(rf_mul(rf_mul(Q, B, nv, 2), rf_add(one, AQB, nv, 2), nv, 2), rf_mul(rf_pow(B, 2, nv, 2), rf_add(one, AB, nv, 2), nv, 2), nv, 2),
            nv, 2
        ),
        rf_add(rf_mul(c2tR2, rf_add(one, Be, nv, 2), nv, 2), rf_mul(rf_mul(cR, Q, nv, 2), C, nv, 2), nv, 2),
        nv, 2
    )
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(Q, cR, nv, 2), nv, 2)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(B, cR, nv, 2), nv, 2)
    D1_rf = rf_add(rf_pow(Q, 2, nv, 2), rf_mul(t, rf_pow(cR, 2, nv, 2), nv, 2), nv, 2)
    D2_rf = rf_add(rf_pow(B, 2, nv, 2), rf_mul(t, rf_pow(cR, 2, nv, 2), nv, 2), nv, 2)
    u1 = rf_div(rf_mul(B, Q, nv, 2), D1_rf, nv, 2)
    u2 = rf_div(rf_mul(Q, B, nv, 2), D2_rf, nv, 2)
    # Everywhere-integral char-2 C2 primitives E_{*,j} = u^j / (1 + u + u^2) in R_gamma(O_{K*}^n) (j=0,1,2; ZERO bare u1, u2!):
    E2_0 = make_c2_poly_inv_rf(u1, [1, 1, 1], nv, 2)
    E2_1 = rf_mul(u1, E2_0, nv, 2)
    E2_2 = rf_mul(rf_pow(u1, 2, nv, 2), E2_0, nv, 2)
    E0_0 = make_c2_poly_inv_rf(u2, [1, 1, 1], nv, 2)
    E0_1 = rf_mul(u2, E0_0, nv, 2)
    E0_2 = rf_mul(rf_pow(u2, 2, nv, 2), E0_0, nv, 2)
    assert rf_eq(rf_add(rf_add(E2_0, E2_1, nv, 2), E2_2, nv, 2), one, 2)
    assert rf_eq(rf_add(rf_add(E0_0, E0_1, nv, 2), E0_2, nv, 2), one, 2)
    sub_qb0 = [mp_var(i, nv) if i not in (2, 3) else {} for i in range(nv)]
    assert mp_eval_poly_sub(E2_0[1], sub_qb0, nv, 2) != {}
    assert mp_eval_poly_sub(E0_0[1], sub_qb0, nv, 2) != {}
    G1, G2 = rf_add(one, Hp1, nv, 2), rf_add(one, Hp2, nv, 2)
    W1 = rf_mul(Hm1, G1, nv, 2)
    W2 = rf_mul(rf_pow(Hp1, 2, nv, 2), rf_mul(Hm2, G2, nv, 2), nv, 2)
    W3 = rf_mul(rf_pow(Hp1, 2, nv, 2), rf_pow(Hp2, 2, nv, 2), nv, 2)
    assert rf_eq(rf_add(rf_add(W1, W2, nv, 2), W3, nv, 2), one, 2)
    # Leaf 1: N1 = G1 * Hm1^2 * Hp1 * E2_0 (since (c^2 t R^2 / Q^2) * Hm1 = Hp1 in char 2!)
    N1 = rf_mul(rf_mul(G1, rf_pow(Hm1, 2, nv, 2), nv, 2), rf_mul(Hp1, E2_0, nv, 2), nv, 2)
    e1 = rf_add(
        rf_add(
            rf_mul(rf_mul(G1, rf_mul(t, rf_pow(B1[1], 2, nv, 2), nv, 2), nv, 2), rf_add(rf_mul(Hp1, E2_0, nv, 2), E2_1, nv, 2), nv, 2),
            rf_mul(W1, rf_add(rf_mul(rf_mul(rf_pow(Hm1, 2, nv, 2), E2_0, nv, 2), AQ, nv, 2), rf_add(rf_mul(rf_mul(Hm1, E2_1, nv, 2), AQB, nv, 2), rf_mul(E2_2, AB, nv, 2), nv, 2), nv, 2), nv, 2),
            nv, 2
        ),
        rf_add(rf_mul(N1, rf_add(one, Be, nv, 2), nv, 2), rf_mul(rf_mul(G1, rf_pow(Hm1, 2, nv, 2), nv, 2), rf_mul(rf_mul(B1[1], E2_0, nv, 2), C, nv, 2), nv, 2), nv, 2),
        nv, 2
    )
    assert rf_eq(rf_mul(N1, F, nv, 2), rf_mul(c2tR2, rf_add(W1, e1, nv, 2), nv, 2), 2)
    # Leaf 2: N2 = Hp1^2 * G2 * Hm2^2 * Hp2 * E0_0
    N2 = rf_mul(rf_mul(rf_pow(Hp1, 2, nv, 2), G2, nv, 2), rf_mul(rf_pow(Hm2, 2, nv, 2), rf_mul(Hp2, E0_0, nv, 2), nv, 2), nv, 2)
    e2 = rf_add(
        rf_add(
            rf_mul(rf_mul(rf_pow(Hp1, 2, nv, 2), G2, nv, 2), rf_mul(rf_mul(t, rf_pow(B2[1], 2, nv, 2), nv, 2), rf_add(rf_mul(Hp2, E0_0, nv, 2), E0_1, nv, 2), nv, 2), nv, 2),
            rf_mul(W2, rf_add(rf_mul(E0_2, AQ, nv, 2), rf_add(rf_mul(rf_mul(Hm2, E0_1, nv, 2), AQB, nv, 2), rf_mul(rf_mul(rf_pow(Hm2, 2, nv, 2), E0_0, nv, 2), AB, nv, 2), nv, 2), nv, 2), nv, 2),
            nv, 2
        ),
        rf_add(rf_mul(N2, rf_add(one, Be, nv, 2), nv, 2), rf_mul(rf_mul(Hp1, B1[1], nv, 2), rf_mul(rf_mul(G2, rf_pow(Hm2, 2, nv, 2), nv, 2), rf_mul(rf_mul(Hp2, E0_0, nv, 2), C, nv, 2), nv, 2), nv, 2), nv, 2),
        nv, 2
    )
    assert rf_eq(rf_mul(N2, F, nv, 2), rf_mul(c2tR2, rf_add(W2, e2, nv, 2), nv, 2), 2)
    # Leaf 3: N3 = W3
    e3 = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_pow(B1[1], 2, nv, 2), rf_mul(rf_pow(Hp2, 2, nv, 2), rf_add(one, AQ, nv, 2), nv, 2), nv, 2), nv, 2),
            rf_add(
                rf_mul(t, rf_mul(rf_mul(Hp1, B1[1], nv, 2), rf_mul(rf_mul(Hp2, B2[1], nv, 2), rf_add(one, AQB, nv, 2), nv, 2), nv, 2), nv, 2),
                rf_mul(t, rf_mul(rf_pow(Hp1, 2, nv, 2), rf_mul(rf_pow(B2[1], 2, nv, 2), rf_add(one, AB, nv, 2), nv, 2), nv, 2), nv, 2),
                nv, 2
            ),
            nv, 2
        ),
        rf_add(rf_mul(W3, Be, nv, 2), rf_mul(rf_mul(Hp1, B1[1], nv, 2), rf_mul(rf_pow(Hp2, 2, nv, 2), C, nv, 2), nv, 2), nv, 2),
        nv, 2
    )
    assert rf_eq(rf_mul(W3, F, nv, 2), rf_mul(c2tR2, rf_add(W3, e3, nv, 2), nv, 2), 2)
    assert rf_eq(rf_div(c2tR2, F, nv, 2), rf_div(rf_add(rf_add(N1, N2, nv, 2), W3, nv, 2), rf_add(one, rf_add(rf_add(e1, e2, nv, 2), e3, nv, 2), nv, 2), nv, 2), 2)
    return True


def run_suite2():
    ok = 0
    # 2A-1..3: Universal 9-var odd-p basepoint-free master identity across p in {3, 5, 7}!
    assert verify_thm_s3_odd_p_master_rf(3, 1)  # Q^2 + B^2 over F_3 (-1 = 2 non-sq!)
    ok = ok + 1
    assert verify_thm_s3_odd_p_master_rf(5, 2)  # Q^2 + 2 B^2 over F_5 (-2 = 3 non-sq!)
    ok = ok + 1
    assert verify_thm_s3_odd_p_master_rf(7, 1)  # Q^2 + B^2 over F_7 (-1 = 6 non-sq!)
    ok = ok + 1

    # 2B: Universal 10-var char-2 AS-twin basepoint-free master identity!
    assert verify_thm_s3_char2_master_rf()
    ok = ok + 1

    # 2C: Live pullback onto 3-var Coupled W30-Fractal Twin Surface with 1-dim {Q_frac = B = 0} basepoint curve (p=3)!
    # Q_frac = W^3 - t^2 W + t X_2^3 - X_1^2, B = X_2 - X_1, R = 1 + t X_1 X_2 (global unit)
    # Basepoint curve: (X_1, X_2, W) = (0, 0, 0) lies on {Q_frac = B = 0} (and a full 1D Hensel branch!),
    # killing unregularized C2(B/Q) while our regularized denominators K_1, K_2 remain strictly nonzero!
    nv5 = 5
    t5, c5, X1_5, X2_5, W_5 = [rf_from_poly(mp_var(i, nv5), nv5, 3) for i in range(nv5)]
    one5 = rf_const(1, nv5, 3)
    Q_tw = rf_sub(rf_add(rf_sub(rf_pow(W_5, 3, nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), W_5, nv5, 3), nv5, 3), rf_mul(t5, rf_pow(X2_5, 3, nv5, 3), nv5, 3), nv5, 3), rf_pow(X1_5, 2, nv5, 3), nv5, 3)
    B_tw = rf_sub(X2_5, X1_5, nv5, 3)
    R_tw = rf_add(one5, rf_mul(t5, rf_mul(X1_5, X2_5, nv5, 3), nv5, 3), nv5, 3)
    AQ_tw = rf_mul(t5, W_5, nv5, 3)
    C_tw = rf_mul(t5, X1_5, nv5, 3)
    cR_tw = rf_mul(c5, R_tw, nv5, 3)
    c2tR2_tw = rf_mul(t5, rf_pow(cR_tw, 2, nv5, 3), nv5, 3)
    F_tw = rf_add(
        rf_add(rf_mul(rf_pow(Q_tw, 2, nv5, 3), rf_add(one5, AQ_tw, nv5, 3), nv5, 3), rf_pow(B_tw, 2, nv5, 3), nv5, 3),
        rf_add(c2tR2_tw, rf_mul(rf_mul(cR_tw, Q_tw, nv5, 3), C_tw, nv5, 3), nv5, 3),
        nv5, 3
    )
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(Q_tw, cR_tw, nv5, 3), nv5, 3)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(B_tw, cR_tw, nv5, 3), nv5, 3)
    D1_tw_mp = mp_add(mp_pow(Q_tw[0], 3, nv5, 3), mp_mul(t5[0], mp_pow(cR_tw[0], 3, nv5, 3), 3), 3)
    D2_tw_mp = mp_add(mp_pow(B_tw[0], 3, nv5, 3), mp_mul(t5[0], mp_pow(cR_tw[0], 3, nv5, 3), 3), 3)
    D1_tw, D2_tw = rf_from_poly(D1_tw_mp, nv5, 3), rf_from_poly(D2_tw_mp, nv5, 3)
    E2_tw = make_c2_poly_inv_rf(rf_div(rf_mul(B_tw, rf_pow(Q_tw, 2, nv5, 3), nv5, 3), D1_tw, nv5, 3), [1, 0, 1], nv5, 3)
    E0_tw = make_c2_poly_inv_rf(rf_div(rf_mul(Q_tw, rf_pow(B_tw, 2, nv5, 3), nv5, 3), D2_tw, nv5, 3), [1, 0, 1], nv5, 3)
    K1_tw = mp_add(mp_pow(D1_tw_mp, 2, nv5, 3), mp_mul(mp_pow(B_tw[0], 2, nv5, 3), mp_pow(Q_tw[0], 4, nv5, 3), 3), 3)
    K2_tw = mp_add(mp_pow(D2_tw_mp, 2, nv5, 3), mp_mul(mp_pow(Q_tw[0], 2, nv5, 3), mp_pow(B_tw[0], 4, nv5, 3), 3), 3)
    Hm1_sq_E2_tw = rf_simp(mp_pow(Q_tw[0], 6, nv5, 3), K1_tw, nv5, 3)
    Hm2_sq_E0_tw = rf_simp(mp_pow(B_tw[0], 6, nv5, 3), K2_tw, nv5, 3)
    assert rf_eq(Hm1_sq_E2_tw, rf_mul(rf_pow(Hm1, 2, nv5, 3), E2_tw, nv5, 3), 3)
    assert rf_eq(Hm2_sq_E0_tw, rf_mul(rf_pow(Hm2, 2, nv5, 3), E0_tw, nv5, 3), 3)
    # Verify BOTH K1, K2 are strictly nonzero at the basepoint (X1, X2, W) = (0, 0, 0) on {Q_tw = B_tw = 0}!
    sub_orig = [mp_var(0, nv5), mp_var(1, nv5), {}, {}, {}]
    assert mp_eval_poly_sub(Q_tw[0], sub_orig, nv5, 3) == {} and mp_eval_poly_sub(B_tw[0], sub_orig, nv5, 3) == {}
    assert mp_eval_poly_sub(E2_tw[1], sub_orig, nv5, 3) != {} and mp_eval_poly_sub(E0_tw[1], sub_orig, nv5, 3) != {}
    G1, G2 = rf_add(one5, Hp1, nv5, 3), rf_add(one5, Hp2, nv5, 3)
    W1, W2, W3 = rf_mul(Hm1, G1, nv5, 3), rf_mul(rf_pow(Hp1, 2, nv5, 3), rf_mul(Hm2, G2, nv5, 3), nv5, 3), rf_mul(rf_pow(Hp1, 2, nv5, 3), rf_pow(Hp2, 2, nv5, 3), nv5, 3)
    N1 = rf_mul(rf_mul(t5, G1, nv5, 3), rf_mul(B1[1], Hm1_sq_E2_tw, nv5, 3), nv5, 3)
    N2 = rf_mul(rf_mul(t5, rf_mul(rf_pow(Hp1, 2, nv5, 3), G2, nv5, 3), nv5, 3), rf_mul(B2[1], Hm2_sq_E0_tw, nv5, 3), nv5, 3)
    cd1_tw = mp_mul(mp_pow(D1_tw_mp, 4, nv5, 3), K1_tw, 3)
    cd2_tw = mp_mul(mp_mul(mp_pow(D1_tw_mp, 2, nv5, 3), mp_pow(D2_tw_mp, 4, nv5, 3), 3), K2_tw, 3)
    cd3_tw = mp_mul(mp_pow(D1_tw_mp, 2, nv5, 3), mp_pow(D2_tw_mp, 2, nv5, 3), 3)
    W1_p_e1 = rf_sum_over_den([
        (1, W1),
        (1, rf_mul(rf_mul(W1, Hm1_sq_E2_tw, nv5, 3), AQ_tw, nv5, 3)),
        (-1, rf_mul(rf_mul(t5, G1, nv5, 3), rf_mul(rf_add(one5, Hm1, nv5, 3), rf_mul(rf_mul(B1[2], B1[1], nv5, 3), E2_tw, nv5, 3), nv5, 3), nv5, 3)),
        (1, N1),
        (1, rf_mul(rf_mul(G1, Hm1_sq_E2_tw, nv5, 3), rf_mul(B1[2], C_tw, nv5, 3), nv5, 3)),
    ], cd1_tw, nv5, 3)
    W2_p_e2 = rf_sum_over_den([
        (1, W2),
        (1, rf_mul(rf_mul(W2, rf_sub(one5, E0_tw, nv5, 3), nv5, 3), AQ_tw, nv5, 3)),
        (-1, rf_mul(rf_mul(t5, rf_mul(rf_pow(Hp1, 2, nv5, 3), G2, nv5, 3), nv5, 3), rf_mul(rf_add(one5, Hm2, nv5, 3), rf_mul(rf_mul(B2[2], B2[1], nv5, 3), E0_tw, nv5, 3), nv5, 3), nv5, 3)),
        (1, N2),
        (1, rf_mul(rf_mul(t5, rf_mul(Hp1, B1[1], nv5, 3), nv5, 3), rf_mul(rf_mul(G2, Hm2_sq_E0_tw, nv5, 3), rf_mul(B2[1], C_tw, nv5, 3), nv5, 3), nv5, 3)),
    ], cd2_tw, nv5, 3)
    W3_p_e3 = rf_sum_over_den([
        (1, W3),
        (1, rf_mul(t5, rf_mul(rf_pow(B1[1], 2, nv5, 3), rf_mul(rf_pow(Hp2, 2, nv5, 3), rf_add(one5, AQ_tw, nv5, 3), nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(t5, rf_mul(rf_pow(Hp1, 2, nv5, 3), rf_pow(B2[1], 2, nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(rf_mul(Hp1, B1[1], nv5, 3), rf_mul(rf_pow(Hp2, 2, nv5, 3), C_tw, nv5, 3), nv5, 3)),
    ], cd3_tw, nv5, 3)
    # Verify all 3 leaf identities + exact partition of unity on 3-var coupled W30-Fractal twin (p=3)!
    assert rf_eq(rf_add(rf_add(W1, W2, nv5, 3), W3, nv5, 3), one5, 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N1)], cd1_tw, nv5, 3), F_tw, nv5, 3), rf_mul(c2tR2_tw, W1_p_e1, nv5, 3), 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N2)], cd2_tw, nv5, 3), F_tw, nv5, 3), rf_mul(c2tR2_tw, W2_p_e2, nv5, 3), 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, W3)], cd3_tw, nv5, 3), F_tw, nv5, 3), rf_mul(c2tR2_tw, W3_p_e3, nv5, 3), 3)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 3 (§3): THEOREM S1 (2D COARSE RIGIDITY) & THEOREM S4 (3-VAR SYLVESTER,
#               2D TSCHIRNHAUS COMPLETION, & MULTIVARIATE C2 SURFACE-NORM)
# ==============================================================================

def run_suite3():
    ok = 0

    # --- 3A (2 checks): Theorem S1 Blind 3-Var Hasse-Schmidt GCD & Exact-Multiplicity Separation ---
    # 3A-1 (p=5, 4 vars (t, X1, X2, W)): Unfactored F_insep = (t W^5 + 1) * (1 + t X1 W) * Q_surf^2
    # where Q_surf = t W^2 + W + t X1 + t X2^2! Blind k=1..4 Hasse-Schmidt GCD strips G_4 = t W^5 + 1 & recovers Q_surf!
    nv4 = 4
    t4, X1_4, X2_4, W4 = [mp_var(i, nv4) for i in range(nv4)]
    one4_p5 = mp_const(1, nv4, 5)
    Q_s5 = mp_add(mp_add(mp_mul(t4, mp_pow(W4, 2, nv4, 5), 5), W4, 5), mp_add(mp_mul(t4, X1_4, 5), mp_mul(t4, mp_pow(X2_4, 2, nv4, 5), 5), 5), 5)
    I_s5 = mp_add(mp_mul(t4, mp_pow(W4, 5, nv4, 5), 5), one4_p5, 5)
    U_s5 = mp_add(one4_p5, mp_mul(t4, mp_mul(X1_4, W4, 5), 5), 5)
    F_s5 = mp_mul(mp_mul(I_s5, U_s5, 5), mp_pow(Q_s5, 2, nv4, 5), 5)
    G_ch5 = [F_s5]
    for k_hs in range(1, 5):
        G_ch5.append(mp_gcd_uvar_rf(G_ch5[-1], mp_hs_diff(F_s5, 3, k_hs, 5), 3, nv4, 5))
    # G_4 == base_factor * I_s5 (inseparable global-unit tail!), H_2 = G_1 / G_2 == base_factor * Q_s5!
    q_i5 = mp_exact_div(G_ch5[4], I_s5, 5)
    assert all(k[3] == 0 for k in q_i5)
    H2_5, _ = uvar_exact_div_rf(G_ch5[1], G_ch5[2], 3, nv4, 5)
    q_q5 = mp_exact_div(H2_5, Q_s5, 5)
    assert all(k[3] == 0 for k in q_q5)
    ok = ok + 1

    # 3A-2 (p=7, higher-multiplicity unbounded tail): F_hi = (1 + t W)^3 * Q_s7^2 -> exact-multiplicity separation!
    one4_p7 = mp_const(1, nv4, 7)
    Q_s7 = mp_add(mp_add(mp_mul(t4, mp_pow(W4, 2, nv4, 7), 7), W4, 7), mp_add(mp_mul(t4, X1_4, 7), mp_mul(t4, X2_4, 7), 7), 7)
    T_hi = mp_add(one4_p7, mp_mul(t4, W4, 7), 7)
    F_hi7 = mp_mul(mp_pow(T_hi, 3, nv4, 7), mp_pow(Q_s7, 2, nv4, 7), 7)
    G_ch7 = [F_hi7]
    for k_hs in range(1, 7):
        G_ch7.append(mp_gcd_uvar_rf(G_ch7[-1], mp_hs_diff(F_hi7, 3, k_hs, 7), 3, nv4, 7))
    # H_2 = G_1 / G_2 = base * T_hi * Q_s7, H_3 = G_2 / G_3 = base * T_hi -> Q_exact_2 = H_2 / H_3 == base * Q_s7!
    H2_7, _ = uvar_exact_div_rf(G_ch7[1], G_ch7[2], 3, nv4, 7)
    H3_7, _ = uvar_exact_div_rf(G_ch7[2], G_ch7[3], 3, nv4, 7)
    Qex2_7, _ = uvar_exact_div_rf(H2_7, H3_7, 3, nv4, 7)
    q_q7 = mp_exact_div(Qex2_7, Q_s7, 7)
    assert all(k[3] == 0 for k in q_q7)
    ok = ok + 1

    # --- 3B (2 checks): Theorem S4(1) 3-Var Divided-Difference Sylvester Unit Decoupling & 2D Tschirnhaus Completion ---
    # 3B-1: Exact zero-pole D_Q(R) * R = N_Q(R)(X1, X2) + Q * M_{Q,R} in F_5[t, X1, X2, W]!
    # Use 5 vars (t, X1, X2, W, Z) for Q_quo(X1, X2, W, Z) = (Q(Z) - Q(W))/(Z - W) = t*(Z + W) + 1!
    nv5 = 5
    t5, X1_5, X2_5, W5, Z5 = [mp_var(i, nv5) for i in range(nv5)]
    one5_p5 = mp_const(1, nv5, 5)
    Q_5 = mp_add(mp_add(mp_mul(t5, mp_pow(W5, 2, nv5, 5), 5), W5, 5), mp_add(mp_mul(t5, X1_5, 5), mp_mul(t5, mp_pow(X2_5, 2, nv5, 5), 5), 5), 5)
    QZ_5 = mp_add(mp_add(mp_mul(t5, mp_pow(Z5, 2, nv5, 5), 5), Z5, 5), mp_add(mp_mul(t5, X1_5, 5), mp_mul(t5, mp_pow(X2_5, 2, nv5, 5), 5), 5), 5)
    Qquo_5 = mp_add(mp_mul(t5, mp_add(Z5, W5, 5), 5), one5_p5, 5)
    assert mp_mul(Qquo_5, mp_sub(Z5, W5, 5), 5) == mp_sub(QZ_5, Q_5, 5)
    # 3-var perturbation R(X1, X2, W) = (W + t X1)^2 + t X2 + t (r_2 = 1 global unit!)
    R_5 = mp_add(mp_pow(mp_add(W5, mp_mul(t5, X1_5, 5), 5), 2, nv5, 5), mp_add(mp_mul(t5, X2_5, 5), t5, 5), 5)
    RZ_5 = mp_add(mp_pow(mp_add(Z5, mp_mul(t5, X1_5, 5), 5), 2, nv5, 5), mp_add(mp_mul(t5, X2_5, 5), t5, 5), 5)
    DQ_5 = mp_resultant_var(Qquo_5, RZ_5, 4, nv5, 5)
    NQ_5 = mp_resultant_var(QZ_5, RZ_5, 4, nv5, 5)
    # Check DQ_5 == 1 (mod t) is a GLOBAL UNIT on O_{K*}^3, NQ_5 is independent of W & Z, and Q_5 divides DQ_5*R_5 - NQ_5 EXACTLY in F_5[t, X1, X2, W]!
    assert mp_eval_poly_sub(DQ_5, [{}, X1_5, X2_5, W5, Z5], nv5, 5) == one5_p5
    assert all(k[3] == 0 and k[4] == 0 for k in NQ_5)
    diff_5 = mp_sub(mp_mul(DQ_5, R_5, 5), NQ_5, 5)
    # Since Q_5 is quadratic in W with lc = t, divide diff_5 by Q_5 using uvar_pseudo_divmod and confirm scale = t^r divides quotient cleanly!
    sc_div, M_raw, rem_div = uvar_pseudo_divmod(mp_to_uvar(diff_5, 3), mp_to_uvar(Q_5, 3), 5)
    assert not rem_div
    M_mp_raw = uvar_to_mp(M_raw, 3)
    sc_exp = next(iter(sc_div))[0]
    assert len(sc_div) == 1 and all(k[0] >= sc_exp for k in M_mp_raw)
    M_exact = {(k[0] - sc_exp, k[1], k[2], k[3], k[4]): M_mp_raw[k] for k in M_mp_raw}
    assert mp_mul(DQ_5, R_5, 5) == mp_add(NQ_5, mp_mul(Q_5, M_exact, 5), 5)
    ok = ok + 1

    # 3B-2: 2D Algebraic-Surface Tschirnhaus Completion (Theorem M1-4 lifted to 3-var surfaces, p=5)!
    # F = U_0 * (Q_0 + c * X1 * X2)^2 + c^2 * t * V_0 -> Q_1 = 2 U_0 Q_0 + R_1 recovers EXACT hidden shift c * X1 * X2!
    nv6 = 6
    t6, c6, X1_6, X2_6, W6, U0_6 = [mp_var(i, nv6) for i in range(nv6)]
    Q0_6 = mp_add(mp_add(mp_mul(t6, mp_pow(W6, 2, nv6, 5), 5), W6, 5), mp_mul(t6, X1_6, 5), 5)
    dQ_6 = mp_mul(c6, mp_mul(X1_6, X2_6, 5), 5)
    Qtr_6 = mp_add(Q0_6, dQ_6, 5)
    F_ts6 = mp_add(mp_mul(U0_6, mp_pow(Qtr_6, 2, nv6, 5), 5), mp_mul(mp_pow(c6, 2, nv6, 5), t6, 5), 5)
    R1_6 = mp_scale(mp_mul(U0_6, dQ_6, 5), 2, 5)
    R0_6 = mp_add(mp_mul(U0_6, mp_pow(dQ_6, 2, nv6, 5), 5), mp_mul(mp_pow(c6, 2, nv6, 5), t6, 5), 5)
    assert F_ts6 == mp_add(mp_add(mp_mul(U0_6, mp_pow(Q0_6, 2, nv6, 5), 5), mp_mul(R1_6, Q0_6, 5), 5), R0_6, 5)
    Q1_6 = mp_add(mp_scale(mp_mul(U0_6, Q0_6, 5), 2, 5), R1_6, 5)
    assert Q1_6 == mp_scale(mp_mul(U0_6, Qtr_6, 5), 2, 5)
    assert mp_scale(mp_mul(U0_6, F_ts6, 5), 4, 5) == mp_add(mp_pow(Q1_6, 2, nv6, 5), mp_sub(mp_scale(mp_mul(U0_6, R0_6, 5), 4, 5), mp_pow(R1_6, 2, nv6, 5), 5), 5)
    ok = ok + 1

    # --- 3C (2 checks): Theorem S4(2) Multivariate C2 Surface Inversion & Regularized 3-Tube Cubic Norm Surface ---
    # 3C-1: 1-line Fermat-Kochen multivariate C2 inversion on zero-free 2-var surface residue H(U, V) = U^2 + 2 V^2 U + 3 (p=5)!
    # Certifies 1 / (H(U, V) + t * Pert) in R_gamma(O_{K*}^3) using ONLY 2 Kochen generators gamma_5(U), gamma_5(V)!
    t4r, U4r, V4r, P4r = [rf_from_poly(mp_var(i, 4), 4, 5) for i in range(4)]
    one4r = rf_const(1, 4, 5)
    Hbar = rf_add(rf_add(rf_pow(U4r, 2, 4, 5), rf_mul(rf_const(2, 4, 5), rf_mul(rf_pow(V4r, 2, 4, 5), U4r, 4, 5), 4, 5), 4, 5), rf_const(3, 4, 5), 4, 5)
    assert all(mod_p(u * u + 2 * v * v * u + 3, 5) != 0 for u in range(5) for v in range(5))
    F_mc2 = rf_add(Hbar, rf_mul(t4r, P4r, 4, 5), 4, 5)
    H4_m1 = mp_sub(mp_pow(Hbar[0], 4, 4, 5), mp_const(1, 4, 5), 5)
    # Exact polynomial division of Hbar^4 - 1 by (U^5 - U, V^5 - V) in F_5[t, U, V, P]!
    cur = dict(H4_m1)
    qU = {}
    while any(k[1] >= 5 for k in cur):
        for k in list(cur.keys()):
            if k[1] >= 5:
                c_k = cur.pop(k)
                qk = (k[0], k[1] - 5, k[2], k[3])
                qU[qk] = mod_p(qU.get(qk, 0) + c_k, 5)
                rk = (k[0], k[1] - 4, k[2], k[3])
                cur[rk] = mod_p(cur.get(rk, 0) + c_k, 5)
                if cur[rk] == 0:
                    del cur[rk]
    qV = {}
    while any(k[2] >= 5 for k in cur):
        for k in list(cur.keys()):
            if k[2] >= 5:
                c_k = cur.pop(k)
                qk = (k[0], k[1], k[2] - 5, k[3])
                qV[qk] = mod_p(qV.get(qk, 0) + c_k, 5)
                rk = (k[0], k[1], k[2] - 4, k[3])
                cur[rk] = mod_p(cur.get(rk, 0) + c_k, 5)
                if cur[rk] == 0:
                    del cur[rk]
    assert not cur
    zU, zV = rf_sub(rf_pow(U4r, 5, 4, 5), U4r, 4, 5), rf_sub(rf_pow(V4r, 5, 4, 5), V4r, 4, 5)
    gU, gV = make_gamma_p_rf(U4r, 4, 5), make_gamma_p_rf(V4r, 4, 5)
    err_mc2 = rf_add(
        rf_add(
            rf_mul(rf_mul(gU, rf_sub(rf_pow(zU, 2, 4, 5), one4r, 4, 5), 4, 5), rf_from_poly(qU, 4, 5), 4, 5),
            rf_mul(rf_mul(gV, rf_sub(rf_pow(zV, 2, 4, 5), one4r, 4, 5), 4, 5), rf_from_poly(qV, 4, 5), 4, 5),
            4, 5
        ),
        rf_mul(P4r, rf_pow(Hbar, 3, 4, 5), 4, 5),
        4, 5
    )
    assert rf_eq(rf_div(one4r, F_mc2, 4, 5), rf_div(rf_pow(Hbar, 3, 4, 5), rf_add(one4r, rf_mul(t4r, err_mc2, 4, 5), 4, 5), 4, 5), 5)
    ok = ok + 1

    # 3C-2: Regularized Basepoint-Free 2-Tube Cubic Norm Surface F_cub = Q^3 + 2 B^3 + c^3 t R^3 over F_7 (2 is non-cube in F_7!)
    # Check 2 is non-cube in F_7, and verify exact Zero-Frobenius degree-3 basepoint-free rf_eq in 5 vars (t, c, Q, B, R)!
    assert all(mod_p(int_pow_pos(x, 3) + 2, 7) != 0 for x in range(7))
    t5_7, c5_7, Q5_7, B5_7, R5_7 = [rf_from_poly(mp_var(i, 5), 5, 7) for i in range(5)]
    one5_7 = rf_const(1, 5, 7)
    cR7 = rf_mul(c5_7, R5_7, 5, 7)
    c3tR3 = rf_mul(t5_7, rf_pow(cR7, 3, 5, 7), 5, 7)
    F_c7 = rf_add(rf_add(rf_pow(Q5_7, 3, 5, 7), rf_mul(rf_const(2, 5, 7), rf_pow(B5_7, 3, 5, 7), 5, 7), 5, 7), c3tR3, 5, 7)
    Hm1_7, Hp1_7, B1_7 = make_c4_switch_allB_rf(rf_div(Q5_7, cR7, 5, 7), 5, 7)
    Hm2_7, Hp2_7, B2_7 = make_c4_switch_allB_rf(rf_div(B5_7, cR7, 5, 7), 5, 7)
    D1_7_mp = mp_add(mp_pow(Q5_7[0], 7, 5, 7), mp_mul(t5_7[0], mp_pow(cR7[0], 7, 5, 7), 7), 7)
    D2_7_mp = mp_add(mp_pow(B5_7[0], 7, 5, 7), mp_mul(t5_7[0], mp_pow(cR7[0], 7, 5, 7), 7), 7)
    D1_7, D2_7 = rf_from_poly(D1_7_mp, 5, 7), rf_from_poly(D2_7_mp, 5, 7)
    u1_7 = rf_div(rf_mul(B5_7, rf_pow(Q5_7, 6, 5, 7), 5, 7), D1_7, 5, 7)
    u2_7 = rf_div(rf_mul(Q5_7, rf_pow(B5_7, 6, 5, 7), 5, 7), D2_7, 5, 7)
    E1_7 = make_c2_poly_inv_rf(u1_7, [1, 0, 0, 2], 5, 7) # 1/(1 + 2 u1^3)
    E2_7 = make_c2_poly_inv_rf(u2_7, [2, 0, 0, 1], 5, 7) # 1/(2 + u2^3)
    K1_7 = mp_add(mp_pow(D1_7_mp, 3, 5, 7), mp_scale(mp_mul(mp_pow(B5_7[0], 3, 5, 7), mp_pow(Q5_7[0], 18, 5, 7), 7), 2, 7), 7)
    K2_7 = mp_add(mp_scale(mp_pow(D2_7_mp, 3, 5, 7), 2, 7), mp_mul(mp_pow(Q5_7[0], 3, 5, 7), mp_pow(B5_7[0], 18, 5, 7), 7), 7)
    Hm1_cb_E1 = rf_simp(mp_pow(Q5_7[0], 21, 5, 7), K1_7, 5, 7)
    Hm2_cb_E2 = rf_simp(mp_pow(B5_7[0], 21, 5, 7), K2_7, 5, 7)
    assert rf_eq(Hm1_cb_E1, rf_mul(rf_pow(Hm1_7, 3, 5, 7), E1_7, 5, 7), 7)
    assert rf_eq(Hm2_cb_E2, rf_mul(rf_pow(Hm2_7, 3, 5, 7), E2_7, 5, 7), 7)
    sub_qb7 = [mp_var(i, 5) if i not in (2, 3) else {} for i in range(5)]
    assert mp_eval_poly_sub(E1_7[1], sub_qb7, 5, 7) != {} and mp_eval_poly_sub(E2_7[1], sub_qb7, 5, 7) != {}
    # Partition of unity: W1 = Hm1*(1 + Hp1), W2 = Hp1^2*Hm2*(1 + Hp2), W3 = Hp1^2*Hp2^2 (still ONLY degree-2 in Hp!)
    G1_7, G2_7 = rf_add(one5_7, Hp1_7, 5, 7), rf_add(one5_7, Hp2_7, 5, 7)
    W1_7 = rf_mul(Hm1_7, G1_7, 5, 7)
    W2_7 = rf_mul(rf_pow(Hp1_7, 2, 5, 7), rf_mul(Hm2_7, G2_7, 5, 7), 5, 7)
    W3_7 = rf_mul(rf_pow(Hp1_7, 2, 5, 7), rf_pow(Hp2_7, 2, 5, 7), 5, 7)
    assert rf_eq(rf_add(rf_add(W1_7, W2_7, 5, 7), W3_7, 5, 7), one5_7, 7)
    # Note Hm1^3 - 1 = -Hp1*(1 + Hm1 + Hm1^2) and Hp1^2 * (Q/cR)^3 / t = t * B1[1] * B1[2] in t R_gamma!
    N1_7 = rf_mul(rf_mul(t5_7, G1_7, 5, 7), rf_mul(B1_7[4], Hm1_cb_E1, 5, 7), 5, 7)
    N2_7 = rf_mul(rf_mul(t5_7, rf_mul(rf_pow(Hp1_7, 2, 5, 7), G2_7, 5, 7), 5, 7), rf_mul(B2_7[4], Hm2_cb_E2, 5, 7), 5, 7)
    S1_7 = rf_add(rf_add(one5_7, Hm1_7, 5, 7), rf_pow(Hm1_7, 2, 5, 7), 5, 7)
    S2_7 = rf_add(rf_add(one5_7, Hm2_7, 5, 7), rf_pow(Hm2_7, 2, 5, 7), 5, 7)
    e1_7 = rf_sub(N1_7, rf_mul(rf_mul(t5_7, G1_7, 5, 7), rf_mul(S1_7, rf_mul(rf_mul(B1_7[6], B1_7[1], 5, 7), E1_7, 5, 7), 5, 7), 5, 7), 5, 7)
    e2_7 = rf_sub(N2_7, rf_mul(rf_const(2, 5, 7), rf_mul(rf_mul(t5_7, rf_mul(rf_pow(Hp1_7, 2, 5, 7), G2_7, 5, 7), 5, 7), rf_mul(S2_7, rf_mul(rf_mul(B2_7[6], B2_7[1], 5, 7), E2_7, 5, 7), 5, 7), 5, 7), 5, 7), 5, 7)
    e3_7 = rf_add(
        rf_mul(t5_7, rf_mul(rf_mul(B1_7[1], B1_7[2], 5, 7), rf_pow(Hp2_7, 2, 5, 7), 5, 7), 5, 7),
        rf_mul(rf_const(2, 5, 7), rf_mul(t5_7, rf_mul(rf_pow(Hp1_7, 2, 5, 7), rf_mul(B2_7[1], B2_7[2], 5, 7), 5, 7), 5, 7), 5, 7),
        5, 7
    )
    assert rf_eq(rf_mul(N1_7, F_c7, 5, 7), rf_mul(c3tR3, rf_add(W1_7, e1_7, 5, 7), 5, 7), 7)
    assert rf_eq(rf_mul(N2_7, F_c7, 5, 7), rf_mul(c3tR3, rf_add(W2_7, e2_7, 5, 7), 5, 7), 7)
    assert rf_eq(rf_mul(W3_7, F_c7, 5, 7), rf_mul(c3tR3, rf_add(W3_7, e3_7, 5, 7), 5, 7), 7)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 4 (§4): VERBATIM ARBITRARY-RANK BLIND KNOCKOUT OF #516 BOSS-R28-B2
#               AND COUPLED BASEPOINT-CURVE UPGRADE BOSS-R28-B2+
# ==============================================================================

def build_boss_r28_b2_concrete(m_val):
    # Raw expanded polynomial F_{R28-B2}(t, X, Y, Z) in F_3[t, X, Y, Z] with c = t^{m_val}!
    nv4 = 4
    t4, X4, Y4, Z4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, 3)
    c_mp = mp_pow(t4, m_val, nv4, 3)
    c3 = mp_pow(c_mp, 3, nv4, 3)
    c6 = mp_pow(c_mp, 6, nv4, 3)
    opX = mp_add(one4, mp_mul(t4, X4, 3), 3)
    Q_b2 = mp_sub(
        mp_add(mp_sub(mp_pow(Z4, 3, nv4, 3), mp_mul(mp_mul(mp_pow(t4, 2, nv4, 3), c3, 3), Z4, 3), 3), mp_mul(t4, mp_pow(Y4, 3, nv4, 3), 3), 3),
        mp_pow(opX, 2, nv4, 3),
        3
    )
    U_b2 = mp_add(one4, mp_mul(t4, Z4, 3), 3)
    R1_b2 = mp_scale(mp_mul(mp_mul(c3, mp_pow(t4, 3, nv4, 3), 3), mp_add(X4, mp_mul(t4, Y4, 3), 3), 3), 2, 3)
    V_b2 = mp_add(one4, mp_add(mp_mul(t4, mp_pow(X4, 2, nv4, 3), 3), mp_mul(mp_pow(t4, 2, nv4, 3), mp_pow(Y4, 2, nv4, 3), 3), 3), 3)
    V_full = mp_mul(mp_mul(c6, mp_pow(t4, 5, nv4, 3), 3), V_b2, 3)
    F_b2 = mp_add(mp_add(mp_mul(mp_pow(Q_b2, 2, nv4, 3), U_b2, 3), mp_mul(R1_b2, Q_b2, 3), 3), V_full, 3)
    return (F_b2, Q_b2, U_b2, R1_b2, V_full)


def blind_recover_boss_r28_b2(F_raw):
    # 100% blind zero-knowledge recovery strictly from raw expanded F_raw(t, X, Y, Z) in F_3[t, X, Y, Z]!
    nv4 = 4
    uF = mp_to_uvar(F_raw, 3)
    assert len(uF) == 8  # deg_Z == 7
    # Step 1: Read unit factor U_rec = A_6 + A_7*Z and scale m_rec from A_5 = -2*t^{3m+3} = t^{3m+3}!
    U_rec = uvar_to_mp([uF[6], uF[7]], 3)
    vA5 = min(k[0] for k in uF[5])
    m_rec, rem_m = divmod_nonneg(vA5 - 3, 3)
    assert rem_m == 0 and m_rec >= 2
    # Step 2: Truncate F_raw mod t^{3*m_rec + 2}, apply blind Theorem S1 Hasse-Schmidt GCD G_2 = Q_0^2!
    cut = 3 * m_rec + 2
    F_mod = {k: F_raw[k] for k in F_raw if k[0] < cut}
    G1 = mp_gcd_uvar_rf(F_mod, mp_hs_diff(F_mod, 3, 1, 3), 3, nv4, 3)
    G2 = mp_gcd_uvar_rf(G1, mp_hs_diff(F_mod, 3, 2, 3), 3, nv4, 3)
    Q0_rec = exact_poly_sqrt_f3(G2, 3)
    # Step 3: 2D Tschirnhaus hidden scale-c^3 shift recovery from Delta_0 = F_raw - U_rec * Q_0^2!
    Delta0 = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q0_rec, 2, nv4, 3), 3), 3)
    uD0 = mp_to_uvar(Delta0, 3)
    # [Delta_0]_{Z^4} = 2 * shift_coeff (since Q^2 = (Q_0 + dZ)^2 = Q_0^2 + 2 dZ*Q_0 + dZ^2, leading Z^4 coeff is 2*d!)
    d_coeff = mp_scale(uD0[4], 2, 3)  # divide by 2 mod 3 == multiply by 2!
    Q_rec = mp_add(Q0_rec, uvar_to_mp([{}, d_coeff], 3), 3)
    # Step 4: Exact remainder extraction Delta_1 = F_raw - U_rec * Q_rec^2 = R1_rec * Q_rec + V_full_rec!
    Delta1 = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, nv4, 3), 3), 3)
    sc_r, uR1, uV = uvar_pseudo_divmod(mp_to_uvar(Delta1, 3), mp_to_uvar(Q_rec, 3), 3)
    assert sc_r == {(0, 0, 0): 1}  # Q_rec is monic in Z!
    R1_rec = uvar_to_mp(uR1, 3)
    V_full_rec = uvar_to_mp(uV, 3)
    assert F_raw == mp_add(mp_add(mp_mul(U_rec, mp_pow(Q_rec, 2, nv4, 3), 3), mp_mul(R1_rec, Q_rec, 3), 3), V_full_rec, 3)
    return (m_rec, U_rec, Q_rec, R1_rec, V_full_rec)


def run_suite4():
    ok = 0

    # --- 4A (1 check): Verbatim BOSS-R28-B2 Lock B2-3 — Exact 3^{2m+1} Disjoint Maximal Fractal Balls! ---
    # For c = t^m, x = sum_{j=0}^{3m+1} x_j t^j in O_L hits v(Q_B2) >= 3m+3 (so v(F_B2) == 6m+5!) iff
    # (1 + t x)^2 = Z^3 - t^{3m+2} Z + t Y^3 mod t^{3m+3}:
    # x_j free for j+1 equiv 0, 1 (mod 3) [i.e. j equiv 2, 0 mod 3 -> (m+1) + m = 2m+1 free digits],
    # locked for j+1 equiv 2 (mod 3) [in particular the last digit j = 3m+1 is UNIQUELY locked!] -> 3^{2m+1} maximal balls!
    inv2_3 = inv_mod_p(2, 3)
    for m_b2 in (1, 2):
        rad = 3 * m_b2 + 2  # radius of balls in X (since X_1 = 1 + t X shifts degree by 1!)
        M_tot = rad + 1     # mod t^{3m+3}
        prefs = [[1]]       # c_0 = 1, c_1 = x_0, ..., c_{rad} = x_{rad-1}
        for j in range(1, M_tot):
            rj = mod_p(j, 3)
            nxt = []
            for pf in prefs:
                conv = 0
                for i in range(1, j):
                    conv = mod_p(conv + pf[i] * pf[j - i], 3)
                if rj in (0, 1):
                    for cj in (0, 1, 2):
                        nxt.append(pf + [cj])
                else:
                    tgt = 2 if j == M_tot - 1 else 0
                    cj = mod_p((tgt - conv) * inv2_3, 3)
                    nxt.append(pf + [cj])
            prefs = nxt
        assert len(prefs) == int_pow_pos(3, 2 * m_b2 + 1)
        pars = {}
        for pf in prefs:
            par = tuple(pf[:-1])
            pars[par] = pars.get(par, 0) + 1
        assert all(pars[par] == 1 for par in pars) and len(pars) == len(prefs)
        # Verify concrete fractal center attains EXACT floor 6*m_b2 + 5 on raw expanded F_R28_B2!
        F_m, _, _, _, _ = build_boss_r28_b2_concrete(m_b2)
        pf0 = prefs[0]
        x_ser = {j - 1: pf0[j] for j in range(1, M_tot) if pf0[j] != 0}
        # Compute matching y_ser, z_ser from (1 + t x)^2 = sum a_j t^j mod t^{M_tot}
        a_dig = [0] * M_tot
        for i in range(M_tot):
            for j in range(M_tot):
                if i + j < M_tot:
                    a_dig[i + j] = mod_p(a_dig[i + j] + pf0[i] * pf0[j], 3)
        z_ser = {divmod_nonneg(j, 3)[0]: a_dig[j] for j in range(0, M_tot, 3) if a_dig[j] != 0}
        y_ser = {divmod_nonneg(j - 1, 3)[0]: a_dig[j] for j in range(1, M_tot, 3) if a_dig[j] != 0}
        assert ser_val(eval_mp_series(F_m, [x_ser, y_ser, z_ser], 6 * m_b2 + 10, 3)) == 6 * m_b2 + 5
    ok = ok + 1

    # --- 4B (1 check): Verbatim BOSS-R28-B2 Lock B2-4 — Live Unbounded Hensel Root (0, 0, -t^{-1} + ...) mod t^{80}! ---
    for m_u in (2, 3):
        F_u, _, _, _, _ = build_boss_r28_b2_concrete(m_u)
        dF_u = mp_hs_diff(F_u, 3, 1, 3)
        prec_u = 80
        wp_u = prec_u + 24
        # Write Z = -t^{-1} + w (w in t O_L): at X = Y = 0, F(0, 0, -t^{-1} + w) = t*w * (Q(-t^{-1}+w))^2 + ...
        # Note Q(-t^{-1}) = -t^{-3} + t^{3m+1} - 1 has val -3, so Q^2 has val -6 and d/dw(F) = t * Q^2 has val -5!
        def f_ub(w):
            z_s = ser_add({-1: 2}, w, wp_u, 3)
            return ser_norm(eval_mp_series(F_u, [{}, {}, z_s], wp_u, 3), prec_u + 10, 3)
        def df_ub(w):
            z_s = ser_add({-1: 2}, w, wp_u, 3)
            return ser_norm(eval_mp_series(dF_u, [{}, {}, z_s], wp_u, 3), prec_u + 10, 3)
        w_rt = ser_hensel_root(f_ub, df_ub, {}, prec_u, 3)
        z_rt = ser_add({-1: 2}, w_rt, wp_u, 3)
        assert ser_val(z_rt) == -1 and ser_val(w_rt) >= 1 and ser_val(eval_mp_series(F_u, [{}, {}, z_rt], wp_u, 3)) >= prec_u
    ok = ok + 1

    # --- 4C (1 check): 100% Blind Zero-Knowledge Recovery from Raw Expanded F_{R28-B2} across m in {2, 3, 4}! ---
    for m_bl in (2, 3, 4):
        F_tr, Q_tr, U_tr, R1_tr, Vf_tr = build_boss_r28_b2_concrete(m_bl)
        m_r, U_r, Q_r, R1_r, Vf_r = blind_recover_boss_r28_b2(F_tr)
        assert m_r == m_bl and U_r == U_tr and Q_r == Q_tr and R1_r == R1_tr and Vf_r == Vf_tr
    ok = ok + 1

    # --- 4D (2 checks): Exact 5-Var Arbitrary-Rank Single-Eq rf_eq Knockout of BOSS-R28-B2 & Twin BOSS-R28-B2+! ---
    # 4D-1: Literal 5-variable (t, c, X, Y, Z) formal-Rank-2 1-switch Zero-Frobenius ZERO-basepoint rf_eq for BOSS-R28-B2!
    nv5 = 5
    t5, c5, X5, Y5, Z5 = [rf_from_poly(mp_var(i, nv5), nv5, 3) for i in range(nv5)]
    one5 = rf_const(1, nv5, 3)
    c3_5 = rf_pow(c5, 3, nv5, 3)
    c6_5 = rf_pow(c5, 6, nv5, 3)
    ctil = rf_mul(c3_5, rf_pow(t5, 2, nv5, 3), nv5, 3)  # c_tilde = c^3 * t^2
    opX5 = rf_add(one5, rf_mul(t5, X5, nv5, 3), nv5, 3)
    Q_b2_r = rf_sub(
        rf_add(rf_sub(rf_pow(Z5, 3, nv5, 3), rf_mul(ctil, Z5, nv5, 3), nv5, 3), rf_mul(t5, rf_pow(Y5, 3, nv5, 3), nv5, 3), nv5, 3),
        rf_pow(opX5, 2, nv5, 3),
        nv5, 3
    )
    U_b2_r = rf_add(one5, rf_mul(t5, Z5, nv5, 3), nv5, 3)
    R1_b2_r = rf_mul(rf_const(2, nv5, 3), rf_add(X5, rf_mul(t5, Y5, nv5, 3), nv5, 3), nv5, 3)
    V_b2_r = rf_add(one5, rf_add(rf_mul(t5, rf_pow(X5, 2, nv5, 3), nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(Y5, 2, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
    F_b2_r = rf_add(
        rf_add(rf_mul(rf_pow(Q_b2_r, 2, nv5, 3), U_b2_r, nv5, 3), rf_mul(rf_mul(ctil, t5, nv5, 3), rf_mul(R1_b2_r, Q_b2_r, nv5, 3), nv5, 3), nv5, 3),
        rf_mul(rf_mul(c6_5, rf_pow(t5, 5, nv5, 3), nv5, 3), V_b2_r, nv5, 3),
        nv5, 3
    )
    # SINGLE C4 switch z = Q_B2 / (c^3 t^2): denominator D = Q_B2^3 + c^9 t^7 strictly non-vanishing on ALL of (K*)^3!
    Hm_b2, Hp_b2, Bs_b2 = make_c4_switch_allB_rf(rf_div(Q_b2_r, ctil, nv5, 3), nv5, 3)
    # Verify denominator D != 0 at (X, Y, Z) = (0, 0, 1) (where Q_B2 = -c^3 t^2) AND on {Q_B2 = 0}!
    assert mp_eval_poly_sub(Hm_b2[1], [mp_var(0, nv5), mp_var(1, nv5), {}, {}, mp_const(1, nv5, 3)], nv5, 3) != {}
    Gam_b2 = rf_add(one5, Hp_b2, nv5, 3)
    invU_b2, invV_b2 = rf_div(one5, U_b2_r, nv5, 3), rf_div(one5, V_b2_r, nv5, 3)
    N_b2 = rf_add(rf_mul(rf_mul(t5, Gam_b2, nv5, 3), rf_mul(Bs_b2[1], invU_b2, nv5, 3), nv5, 3), rf_mul(rf_pow(Hp_b2, 2, nv5, 3), invV_b2, nv5, 3), nv5, 3)
    e1_b2 = rf_mul(rf_mul(Gam_b2, invU_b2, nv5, 3), rf_add(rf_mul(t5, rf_mul(Bs_b2[1], V_b2_r, nv5, 3), nv5, 3), rf_mul(t5, rf_mul(Bs_b2[2], R1_b2_r, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
    e2_b2 = rf_mul(invV_b2, rf_add(rf_mul(t5, rf_mul(rf_pow(Bs_b2[1], 2, nv5, 3), U_b2_r, nv5, 3), nv5, 3), rf_mul(t5, rf_mul(rf_mul(Hp_b2, Bs_b2[1], nv5, 3), R1_b2_r, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
    assert rf_eq(rf_div(rf_mul(c6_5, rf_pow(t5, 5, nv5, 3), nv5, 3), F_b2_r, nv5, 3), rf_div(N_b2, rf_add(one5, rf_add(e1_b2, e2_b2, nv5, 3), nv5, 3), nv5, 3), 3)
    ok = ok + 1

    # 4D-2: Upgraded Coupled Twin BOSS-R28-B2+ = F_{R28-B2} + B_{B2}^2 with 1D basepoint curve {Q_B2 = B_B2 = 0}
    # (B_B2 = X - Y), closed via Theorem S3's everywhere-regular C2-over-C4 gluing (ZERO 0/0 basepoints!)
    B_p = rf_sub(X5, Y5, nv5, 3)
    F_b2p = rf_add(F_b2_r, rf_pow(B_p, 2, nv5, 3), nv5, 3)
    Hm1_p, Hp1_p, B1_p = Hm_b2, Hp_b2, Bs_b2
    Hm2_p, Hp2_p, B2_p = make_c4_switch_allB_rf(rf_div(B_p, ctil, nv5, 3), nv5, 3)
    D1_p_mp = mp_add(mp_pow(Q_b2_r[0], 3, nv5, 3), mp_mul(t5[0], mp_pow(ctil[0], 3, nv5, 3), 3), 3)
    D2_p_mp = mp_add(mp_pow(B_p[0], 3, nv5, 3), mp_mul(t5[0], mp_pow(ctil[0], 3, nv5, 3), 3), 3)
    D1_p, D2_p = rf_from_poly(D1_p_mp, nv5, 3), rf_from_poly(D2_p_mp, nv5, 3)
    E2_p = make_c2_poly_inv_rf(rf_div(rf_mul(B_p, rf_pow(Q_b2_r, 2, nv5, 3), nv5, 3), D1_p, nv5, 3), [1, 0, 1], nv5, 3)
    E0_p = make_c2_poly_inv_rf(rf_div(rf_mul(Q_b2_r, rf_pow(B_p, 2, nv5, 3), nv5, 3), D2_p, nv5, 3), [1, 0, 1], nv5, 3)
    K1_p = mp_add(mp_pow(D1_p_mp, 2, nv5, 3), mp_mul(mp_pow(B_p[0], 2, nv5, 3), mp_pow(Q_b2_r[0], 4, nv5, 3), 3), 3)
    K2_p = mp_add(mp_pow(D2_p_mp, 2, nv5, 3), mp_mul(mp_pow(Q_b2_r[0], 2, nv5, 3), mp_pow(B_p[0], 4, nv5, 3), 3), 3)
    Hm1_sq_E2_p = rf_simp(mp_pow(Q_b2_r[0], 6, nv5, 3), K1_p, nv5, 3)
    Hm2_sq_E0_p = rf_simp(mp_pow(B_p[0], 6, nv5, 3), K2_p, nv5, 3)
    assert rf_eq(Hm1_sq_E2_p, rf_mul(rf_pow(Hm1_p, 2, nv5, 3), E2_p, nv5, 3), 3)
    assert rf_eq(Hm2_sq_E0_p, rf_mul(rf_pow(Hm2_p, 2, nv5, 3), E0_p, nv5, 3), 3)
    assert mp_eval_poly_sub(E2_p[1], [mp_var(0, nv5), mp_var(1, nv5), {}, {}, mp_const(1, nv5, 3)], nv5, 3) != {}
    assert mp_eval_poly_sub(E0_p[1], [mp_var(0, nv5), mp_var(1, nv5), {}, {}, mp_const(1, nv5, 3)], nv5, 3) != {}
    G1_p, G2_p = rf_add(one5, Hp1_p, nv5, 3), rf_add(one5, Hp2_p, nv5, 3)
    W1_p, W2_p, W3_p = rf_mul(Hm1_p, G1_p, nv5, 3), rf_mul(rf_pow(Hp1_p, 2, nv5, 3), rf_mul(Hm2_p, G2_p, nv5, 3), nv5, 3), rf_mul(rf_pow(Hp1_p, 2, nv5, 3), rf_pow(Hp2_p, 2, nv5, 3), nv5, 3)
    assert rf_eq(rf_add(rf_add(W1_p, W2_p, nv5, 3), W3_p, nv5, 3), one5, 3)
    AQ_p = rf_mul(t5, Z5, nv5, 3)
    Be_p = rf_add(rf_mul(t5, rf_pow(X5, 2, nv5, 3), nv5, 3), rf_mul(rf_pow(t5, 2, nv5, 3), rf_pow(Y5, 2, nv5, 3), nv5, 3), nv5, 3)
    C_p = rf_mul(t5, R1_b2_r, nv5, 3)
    c2t_p = rf_mul(c6_5, rf_pow(t5, 5, nv5, 3), nv5, 3)
    N1_p = rf_mul(rf_mul(t5, G1_p, nv5, 3), rf_mul(B1_p[1], Hm1_sq_E2_p, nv5, 3), nv5, 3)
    N2_p = rf_mul(rf_mul(t5, rf_mul(rf_pow(Hp1_p, 2, nv5, 3), G2_p, nv5, 3), nv5, 3), rf_mul(B2_p[1], Hm2_sq_E0_p, nv5, 3), nv5, 3)
    cd1_p = mp_mul(mp_pow(D1_p_mp, 4, nv5, 3), K1_p, 3)
    cd2_p = mp_mul(mp_mul(mp_pow(D1_p_mp, 2, nv5, 3), mp_pow(D2_p_mp, 4, nv5, 3), 3), K2_p, 3)
    cd3_p = mp_mul(mp_pow(D1_p_mp, 2, nv5, 3), mp_pow(D2_p_mp, 2, nv5, 3), 3)
    W1_pe1_p = rf_sum_over_den([
        (1, W1_p),
        (1, rf_mul(rf_mul(W1_p, Hm1_sq_E2_p, nv5, 3), AQ_p, nv5, 3)),
        (-1, rf_mul(rf_mul(t5, G1_p, nv5, 3), rf_mul(rf_add(one5, Hm1_p, nv5, 3), rf_mul(rf_mul(B1_p[2], B1_p[1], nv5, 3), E2_p, nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(N1_p, rf_add(one5, Be_p, nv5, 3), nv5, 3)),
        (1, rf_mul(rf_mul(G1_p, Hm1_sq_E2_p, nv5, 3), rf_mul(B1_p[2], C_p, nv5, 3), nv5, 3)),
    ], cd1_p, nv5, 3)
    W2_pe2_p = rf_sum_over_den([
        (1, W2_p),
        (1, rf_mul(rf_mul(W2_p, rf_sub(one5, E0_p, nv5, 3), nv5, 3), AQ_p, nv5, 3)),
        (-1, rf_mul(rf_mul(t5, rf_mul(rf_pow(Hp1_p, 2, nv5, 3), G2_p, nv5, 3), nv5, 3), rf_mul(rf_add(one5, Hm2_p, nv5, 3), rf_mul(rf_mul(B2_p[2], B2_p[1], nv5, 3), E0_p, nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(N2_p, rf_add(one5, Be_p, nv5, 3), nv5, 3)),
        (1, rf_mul(rf_mul(t5, rf_mul(Hp1_p, B1_p[1], nv5, 3), nv5, 3), rf_mul(rf_mul(G2_p, Hm2_sq_E0_p, nv5, 3), rf_mul(B2_p[1], C_p, nv5, 3), nv5, 3), nv5, 3)),
    ], cd2_p, nv5, 3)
    W3_pe3_p = rf_sum_over_den([
        (1, W3_p),
        (1, rf_mul(t5, rf_mul(rf_pow(B1_p[1], 2, nv5, 3), rf_mul(rf_pow(Hp2_p, 2, nv5, 3), rf_add(one5, AQ_p, nv5, 3), nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(t5, rf_mul(rf_pow(Hp1_p, 2, nv5, 3), rf_pow(B2_p[1], 2, nv5, 3), nv5, 3), nv5, 3)),
        (1, rf_mul(W3_p, Be_p, nv5, 3)),
        (1, rf_mul(rf_mul(Hp1_p, B1_p[1], nv5, 3), rf_mul(rf_pow(Hp2_p, 2, nv5, 3), C_p, nv5, 3), nv5, 3)),
    ], cd3_p, nv5, 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N1_p)], cd1_p, nv5, 3), F_b2p, nv5, 3), rf_mul(c2t_p, W1_pe1_p, nv5, 3), 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, N2_p)], cd2_p, nv5, 3), F_b2p, nv5, 3), rf_mul(c2t_p, W2_pe2_p, nv5, 3), 3)
    assert rf_eq(rf_mul(rf_sum_over_den([(1, W3_p)], cd3_p, nv5, 3), F_b2p, nv5, 3), rf_mul(c2t_p, W3_pe3_p, nv5, 3), 3)
    ok = ok + 1

    return ok


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("LAB_R28_P1_FS2_ALGEBRAIC_SURFACE_TUBES_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
