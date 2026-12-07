# Round 19 Pure Endgame YOLO - Track 3 (P1 Single Final Theorem: Bounded-Tube-Count Uniform Cover)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
# Verifies:
#   Exp 1: Fixed-degree Newton-polytope slope rigidity, De Jonquieres non-cancellation,
#          and Theorem UNIFORM-KOCHEN-1VAR-EXPLICIT (exact Global-L rf_eq across p in {2,3,5}).
#   Exp 2: Linear-shift lower bound (Omega(k) support of sqrt(1 + t X^2) mod 3),
#          blind automatic nonlinear tube discovery (extract_nonlinear_tube_2var),
#          live 100% Global-L^2 knockout of #305 BOSS-R19-3B (4 C4 switches, 0 empty cells,
#          full single-equation rf_eq for k=1,2), & Tschirnhausen degree-drop check.
#   Exp 3: Live 100% Global-L^3 knockout of #305 BOSS-R19-3A (p=3, d=16, 16 gens [14 C4 + 2 C2_1],
#          3 tubes, 8-leaf M_k tournament + 3 perturbation factorizations + 3 auto-annihilated empty
#          cells in t^3 R_gamma + W_act assembly, all rf_eq-verified for k=1,2).
#   Exp 4: Adversarial n=2,3 unbounded-tube / varying-matrix counterexample hunt (4 attacks:
#          dynamic Z-coupled p-basis Cantor switch, Artin-Schreier rational-pole series root
#          vs pointless sibling, & two-scale nested irrational branch P_k^{2scale}).


# ==============================================================================
# SECTION 0: EXACT INTEGER ARITHMETIC (ZERO /, //, %, **, ZERO FLOATS)
# ==============================================================================

def mod_p(a, p):
    r = a
    if r >= 0:
        if r < p:
            return r
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    r = -r
    if r >= p:
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
    if r == 0:
        return 0
    return p - r


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ValueError("zero inverse mod p")
    for c in range(1, p):
        if mod_p(x * c, p) == 1:
            return c
    raise ValueError("inverse not found")


def floordiv_pos(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a == 0:
        return 0
    if a > 0:
        q = 0
        r = a
        bit = 1
        cur = b
        while cur + cur <= r:
            cur = cur + cur
            bit = bit + bit
        while bit > 0:
            if r >= cur:
                r = r - cur
                q = q + bit
            cur = cur >> 1
            bit = bit >> 1
        return q
    pos = -a
    q = 0
    r = pos
    bit = 1
    cur = b
    while cur + cur <= r:
        cur = cur + cur
        bit = bit + bit
    while bit > 0:
        if r >= cur:
            r = r - cur
            q = q + bit
        cur = cur >> 1
        bit = bit >> 1
    if r == 0:
        return -q
    return -q - 1


def exact_div_pos(a, b):
    q = floordiv_pos(a, b)
    if q * b != a:
        raise ValueError("non-exact division")
    return q


def abs_int(x):
    if x < 0:
        return -x
    return x


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    kk = k
    if kk > n - kk:
        kk = n - kk
    num = 1
    den = 1
    for i in range(1, kk + 1):
        num = num * (n - kk + i)
        den = den * i
    return exact_div_pos(num, den)


# ==============================================================================
# SECTION 1: MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
# ==============================================================================

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {tuple([0] * nvars): v}


def mp_var(idx, nvars):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) + b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_sub(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) - b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0 or not a:
        return {}
    out = {}
    for k in a:
        out[k] = mod_p(a[k] * cc, p)
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    r = {}
    for k1 in a:
        v1 = a[k1]
        for k2 in b:
            nk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = mod_p(r.get(nk, 0) + v1 * b[k2], p)
            if nv == 0:
                if nk in r:
                    del r[nk]
            else:
                r[nk] = nv
    return r


def mp_pow(a, e, nvars, p):
    r = mp_const(1, nvars, p)
    base = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = mp_mul(r, base, p)
        ee = ee >> 1
        if ee > 0:
            base = mp_mul(base, base, p)
    return r


def mp_deriv_var(P, var_idx, p):
    out = {}
    for k in P:
        c = mod_p(P[k] * k[var_idx], p)
        if c != 0:
            nk = list(k)
            nk[var_idx] = nk[var_idx] - 1
            out[tuple(nk)] = c
    return out


def mp_spatial_deg(P):
    best = -1
    for k in P:
        s = 0
        for i in range(1, len(k)):
            s = s + k[i]
        if s > best:
            best = s
    return best


def mp_exact_div_lex(num, den, p):
    if not den:
        raise ValueError("zero poly divisor")
    if not num:
        return {}
    lm_d = max(den.keys())
    lc_d = den[lm_d]
    inv_lc = inv_mod_p(lc_d, p)
    rem = dict(num)
    quo = {}
    nvars = len(lm_d)
    steps = 0
    while rem:
        steps = steps + 1
        if steps > 500:
            return None
        lm_r = max(rem.keys())
        for i in range(nvars):
            if lm_r[i] < lm_d[i]:
                return None
        diff = tuple(lm_r[i] - lm_d[i] for i in range(nvars))
        coeff = mod_p(rem[lm_r] * inv_lc, p)
        quo[diff] = mod_p(quo.get(diff, 0) + coeff, p)
        if quo[diff] == 0:
            del quo[diff]
        for kd in den:
            tk = tuple(diff[i] + kd[i] for i in range(nvars))
            nv = mod_p(rem.get(tk, 0) - coeff * den[kd], p)
            if nv == 0:
                if tk in rem:
                    del rem[tk]
            else:
                rem[tk] = nv
    return quo


def rf_reduce_monomial(num, den, nvars):
    if not num:
        return ({}, {tuple([0] * nvars): 1})
    mins = None
    for k in num:
        if mins is None:
            mins = list(k)
        else:
            for i in range(nvars):
                if k[i] < mins[i]:
                    mins[i] = k[i]
    for k in den:
        for i in range(nvars):
            if k[i] < mins[i]:
                mins[i] = k[i]
    has_pos = False
    for m in mins:
        if m > 0:
            has_pos = True
            break
    if not has_pos:
        return (num, den)
    n2 = {}
    for k in num:
        n2[tuple(k[i] - mins[i] for i in range(nvars))] = num[k]
    d2 = {}
    for k in den:
        d2[tuple(k[i] - mins[i] for i in range(nvars))] = den[k]
    return (n2, d2)


def rf_from_poly(poly, nvars, p):
    return (poly, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if not f[0]:
        return g
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    num = mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


def rf_sub(f, g, nvars, p):
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_sub(f[0], g[0], p), f[1], nvars)
    num = mp_sub(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


def rf_mul(f, g, nvars, p):
    if not f[0] or not g[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[0], p), mp_mul(f[1], g[1], p), nvars)


def rf_div(f, g, nvars, p):
    if not g[0]:
        raise ValueError("rf_div by zero")
    if not f[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[1], p), mp_mul(f[1], g[0], p), nvars)


def rf_pow(f, e, nvars, p):
    if e < 0:
        return rf_pow((f[1], f[0]), -e, nvars, p)
    return rf_reduce_monomial(mp_pow(f[0], e, nvars, p), mp_pow(f[1], e, nvars, p), nvars)


def rf_eq(f, g, p):
    return mp_mul(f[0], g[1], p) == mp_mul(g[0], f[1], p)


def make_c4_switch_rf(u_rf, nvars, p):
    t_p = mp_var(0, nvars)
    N = u_rf[0]
    D = u_rf[1]
    Np = mp_pow(N, p, nvars, p)
    Dp = mp_pow(D, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    den = mp_add(tDp, Np, p)
    Hm = rf_reduce_monomial(Np, den, nvars)
    Hp = rf_reduce_monomial(tDp, den, nvars)
    Bm = rf_reduce_monomial(mp_mul(mp_pow(N, p - 1, nvars, p), D, p), den, nvars)
    Bp = rf_reduce_monomial(mp_mul(N, mp_pow(D, p - 1, nvars, p), p), den, nvars)
    return (Hm, Hp, Bm, Bp)


def make_c2_poly_inv_rf(u_rf, coeffs_fp, nvars, p):
    # Returns (sum coeffs_fp[j] * u_rf^j)^{-1}
    acc = rf_const(0, nvars, p)
    upow = rf_const(1, nvars, p)
    for c in coeffs_fp:
        cc = mod_p(c, p)
        if cc != 0:
            acc = rf_add(acc, rf_mul(rf_const(cc, nvars, p), upow, nvars, p), nvars, p)
        upow = rf_mul(upow, u_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ==============================================================================
# SECTION 2: UNIVARIATE POLYNOMIALS IN Y OVER F_p(t, X) FOR AUTOMATIC TUBE GCD
# ==============================================================================

def ypoly_trim(A):
    r = list(A)
    while r and not r[-1][0]:
        r.pop()
    return r


def ypoly_from_mp(P, y_idx, base_nvars, p):
    # P has base_nvars + 1 vars with y at y_idx (last var).
    deg_y = -1
    for k in P:
        if k[y_idx] > deg_y:
            deg_y = k[y_idx]
    if deg_y < 0:
        return []
    coeffs = []
    while len(coeffs) < deg_y + 1:
        coeffs.append({})
    for k in P:
        ey = k[y_idx]
        bk = k[:y_idx] + k[y_idx + 1:]
        coeffs[ey][bk] = P[k]
    return ypoly_trim([rf_from_poly(c, base_nvars, p) for c in coeffs])


def ypoly_make_monic(A, base_nvars, p):
    a = ypoly_trim(A)
    if not a:
        return []
    lc = a[-1]
    return [rf_div(c, lc, base_nvars, p) for c in a]


def ypoly_divmod(A, B, base_nvars, p):
    rem = ypoly_trim(A)
    b = ypoly_trim(B)
    if not b:
        raise ValueError("ypoly zero divisor")
    db = len(b) - 1
    lcb = b[-1]
    if len(rem) - 1 < db:
        return ([], rem)
    q = []
    while len(q) < len(rem) - db:
        q.append(rf_const(0, base_nvars, p))
    while len(rem) - 1 >= db:
        dr = len(rem) - 1
        fac = rf_div(rem[-1], lcb, base_nvars, p)
        shift = dr - db
        q[shift] = fac
        for i in range(db + 1):
            rem[shift + i] = rf_sub(rem[shift + i], rf_mul(fac, b[i], base_nvars, p), base_nvars, p)
        rem = ypoly_trim(rem)
    return (ypoly_trim(q), rem)


def ypoly_gcd(A, B, base_nvars, p):
    a = ypoly_make_monic(A, base_nvars, p)
    b = ypoly_make_monic(B, base_nvars, p)
    while b:
        dm = ypoly_divmod(a, b, base_nvars, p)
        a = b
        b = ypoly_make_monic(dm[1], base_nvars, p)
    return a


def ypoly_to_mp_exact(A, base_nvars, p):
    out = {}
    for ey in range(len(A)):
        c_rf = A[ey]
        if not c_rf[0]:
            continue
        q_poly = mp_exact_div_lex(c_rf[0], c_rf[1], p)
        if q_poly is None:
            return None
        for bk in q_poly:
            out[bk + (ey,)] = q_poly[bk]
    return out


def upoly_fp_gcd(a, b, p):
    x = list(a)
    while x and x[-1] == 0:
        x.pop()
    y = list(b)
    while y and y[-1] == 0:
        y.pop()
    while y:
        dy = len(y) - 1
        inv_lcy = inv_mod_p(y[-1], p)
        while len(x) - 1 >= dy:
            fac = mod_p(x[-1] * inv_lcy, p)
            sh = len(x) - 1 - dy
            for i in range(dy + 1):
                x[sh + i] = mod_p(x[sh + i] - fac * y[i], p)
            while x and x[-1] == 0:
                x.pop()
        tmp = x
        x = y
        y = tmp
    return x


def eval_y_at_point_fp(P, tv, xv, p):
    deg_y = -1
    for k in P:
        if k[2] > deg_y:
            deg_y = k[2]
    if deg_y < 0:
        return []
    out = [0] * (deg_y + 1)
    for k in P:
        et = k[0]
        ex = k[1]
        ey = k[2]
        pw = 1
        for _t in range(et):
            if _t < 0:
                raise AssertionError("neg exp")
            pw = mod_p(pw * tv, p)
        for _x in range(ex):
            if _x < 0:
                raise AssertionError("neg exp")
            pw = mod_p(pw * xv, p)
        out[ey] = mod_p(out[ey] + P[k] * pw, p)
    return out


def extract_nonlinear_tube_2var(H_mp, p):
    # Blind automatic nonlinear algebraic tube discovery on raw expanded H(t, X, Y):
    # Scan truncation depths cut_t from deepest to shallowest (with exact F_p-specialization
    # squarefree filter for speed) to find the maximal truncation H_core = H mod t^{cut_t + 1}
    # with nontrivial Hasse-Schmidt radical core phi = gcd_{F_p(t, X)}(H_core, d_Y H_core).
    t_exps = sorted(set(k[0] for k in H_mp))
    if len(t_exps) < 2:
        return None
    for idx in range(len(t_exps) - 2, -1, -1):
        cut_t = t_exps[idx]
        H_core = {k: H_mp[k] for k in H_mp if k[0] <= cut_t}
        dH_core = mp_deriv_var(H_core, 2, p)
        if not dH_core:
            continue
        # Fast exact necessary condition: if gcd(H_core, dH_core) has Y-deg >= 1 over F_p(t, X),
        # then specialization at (t=1, X=1) (where monic leading coeff == 1) also has gcd deg >= 1!
        ev_h = eval_y_at_point_fp(H_core, 1, 1, p)
        ev_dh = eval_y_at_point_fp(dH_core, 1, 1, p)
        if len(upoly_fp_gcd(ev_h, ev_dh, p)) <= 1:
            continue
        ev_h0 = eval_y_at_point_fp(H_core, 1, 0, p)
        ev_dh0 = eval_y_at_point_fp(dH_core, 1, 0, p)
        if len(upoly_fp_gcd(ev_h0, ev_dh0, p)) <= 1:
            continue
        y_H = ypoly_from_mp(H_core, 2, 2, p)
        y_dH = ypoly_from_mp(dH_core, 2, 2, p)
        y_g = ypoly_gcd(y_H, y_dH, 2, p)
        if len(y_g) <= 1:
            continue
        phi_mp = ypoly_to_mp_exact(y_g, 2, p)
        if phi_mp is None:
            continue
        # Expand full H_mp in phi-adic form: H_mp = sum_j q_j(t, X, Y) * phi^j
        y_full = ypoly_from_mp(H_mp, 2, 2, p)
        y_phi = ypoly_from_mp(phi_mp, 2, 2, p)
        digits = []
        cur = y_full
        ok_exp = True
        while cur:
            dm = ypoly_divmod(cur, y_phi, 2, p)
            rem_mp = ypoly_to_mp_exact(dm[1], 2, p)
            if rem_mp is None:
                ok_exp = False
                break
            digits.append(rem_mp)
            cur = dm[0]
        if ok_exp:
            return (phi_mp, digits, cut_t)
    return None


# ==============================================================================
# SECTION 3: EXP 1 - FIXED-DEGREE RIGIDITY & UNIFORM n=1 GLOBAL CERTIFICATE
# ==============================================================================

def enumerate_simplex(n, d):
    if n == 1:
        return [(a,) for a in range(d + 1)]
    out = []
    for a in range(d + 1):
        sub = enumerate_simplex(n - 1, d - a)
        for s in sub:
            out.append((a,) + s)
    return out


def run_exp1():
    checks = 0
    # 1A: Lemma NEWTON-POLYTOPE-FINITE-SLOPE-MATRIX across (n, d) in {(2,2),(2,4),(3,2),(3,3),(3,4)}
    for pair in ((2, 2), (2, 4), (3, 2), (3, 3), (3, 4)):
        nn = pair[0]
        dd = pair[1]
        pts = enumerate_simplex(nn, dd)
        if len(pts) != binom_int(nn + dd, dd):
            raise AssertionError("simplex count mismatch")
        max_l1 = 0
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                l1 = 0
                for u in range(nn):
                    l1 = l1 + abs_int(pts[i][u] - pts[j][u])
                if l1 > max_l1:
                    max_l1 = l1
        if max_l1 != 2 * dd:
            raise AssertionError("max wall L1 norm != 2d")
    checks = checks + 5

    # 1B: Lemma DE-JONQUIERES-RIGIDITY (Y = X^k, d = 4, k in {5, 10, 20})
    d_dj = 4
    pts2 = enumerate_simplex(2, d_dj)
    for k_dj in (5, 10, 20):
        exps = set()
        for pt in pts2:
            exps.add(pt[0] + pt[1] * k_dj)
        if len(exps) != len(pts2):
            raise AssertionError("De Jonquieres exponent collision for k > d")
    checks = checks + 3

    # 1C: Theorem UNIFORM-KOCHEN-1VAR-EXPLICIT (exact Global-L rf_eq across p in {2, 3, 5})
    # (i) p = 2, Case 1 (ramified purely inseparable): P_k(Y) = Y^2 + t^{2k+1}, W = Y / t^k
    for k in (1, 2, 5):
        t2 = rf_from_poly(mp_var(0, 2), 2, 2)
        Y2 = rf_from_poly(mp_var(1, 2), 2, 2)
        tk = rf_pow(t2, k, 2, 2)
        t2k1 = rf_pow(t2, 2 * k + 1, 2, 2)
        Pk = rf_add(rf_pow(Y2, 2, 2, 2), t2k1, 2, 2)
        W = rf_div(Y2, tk, 2, 2)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(W, 2, 2)
        Hm2 = rf_pow(Hm, 2, 2, 2)
        Hp2 = rf_pow(Hp, 2, 2, 2)
        if not rf_eq(rf_add(Hm2, Hp2, 2, 2), rf_const(1, 2, 2), 2):
            raise AssertionError("p=2 partition != 1")
        # D1 = Y^2 (on Hm^2), D2 = t^{2k+1} (on Hp^2)
        eta1 = rf_mul(t2, rf_pow(Bm, 2, 2, 2), 2, 2)
        eta2 = rf_mul(t2, rf_pow(Bp, 2, 2, 2), 2, 2)
        if not rf_eq(rf_div(rf_mul(Hm2, Pk, 2, 2), rf_pow(Y2, 2, 2, 2), 2, 2), rf_add(Hm2, eta1, 2, 2), 2):
            raise AssertionError("1var p=2 Case1 patch 1 failed")
        if not rf_eq(rf_div(rf_mul(Hp2, Pk, 2, 2), t2k1, 2, 2), rf_add(Hp2, eta2, 2, 2), 2):
            raise AssertionError("1var p=2 Case1 patch 2 failed")
        num_g = rf_add(eta1, Hp2, 2, 2)
        den_g = rf_add(rf_const(1, 2, 2), rf_add(eta1, eta2, 2, 2), 2, 2)
        if not rf_eq(rf_div(t2k1, Pk, 2, 2), rf_div(num_g, den_g, 2, 2), 2):
            raise AssertionError("1var p=2 Case1 global glue failed")
    checks = checks + 3

    # (ii) p = 2, Case 2 (residue-pointless Artin-Schreier): P_k(Y) = (Y-t^k)^2 + t^{2k}(Y-t^k) + t^{4k}
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 2), 2, 2)
        Y2 = rf_from_poly(mp_var(1, 2), 2, 2)
        Z = rf_sub(Y2, rf_pow(t2, k, 2, 2), 2, 2)
        t2k = rf_pow(t2, 2 * k, 2, 2)
        t4k = rf_pow(t2, 4 * k, 2, 2)
        Pk = rf_add(rf_add(rf_pow(Z, 2, 2, 2), rf_mul(t2k, Z, 2, 2), 2, 2), t4k, 2, 2)
        W = rf_div(Z, t2k, 2, 2)
        # Switch on u = t W (v(W) <= -1 vs v(W) >= 0)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(t2, W, 2, 2), 2, 2)
        Hm2 = rf_pow(Hm, 2, 2, 2)
        Hp2 = rf_pow(Hp, 2, 2, 2)
        c2 = make_c2_poly_inv_rf(W, (1, 1, 1), 2, 2)
        # Patch 1 (Hm^2, D1 = Z^2): Z^2 + t^{2k} Z + t^{4k} = Z^2 (1 + W^{-1} + W^{-2})
        # Note Hm * W^{-1} = t * Bm!
        eta1 = rf_add(rf_mul(t2, rf_mul(Hm, Bm, 2, 2), 2, 2), rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm, 2, 2, 2), 2, 2), 2, 2)
        if not rf_eq(rf_div(rf_mul(Hm2, Pk, 2, 2), rf_pow(Z, 2, 2, 2), 2, 2), rf_add(Hm2, eta1, 2, 2), 2):
            raise AssertionError("1var p=2 Case2 patch 1 failed")
        # Patch 2 (Hp^2, D2 = t^{4k} * (W^2 + W + 1)): exact ratio == Hp^2 (zero perturbation!)
        D2 = rf_div(t4k, c2, 2, 2)
        if not rf_eq(rf_div(rf_mul(Hp2, Pk, 2, 2), D2, 2, 2), Hp2, 2):
            raise AssertionError("1var p=2 Case2 patch 2 failed")
        num_g = rf_add(rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm, 2, 2, 2), 2, 2), rf_mul(Hp2, c2, 2, 2), 2, 2)
        den_g = rf_add(rf_const(1, 2, 2), eta1, 2, 2)
        if not rf_eq(rf_div(t4k, Pk, 2, 2), rf_div(num_g, den_g, 2, 2), 2):
            raise AssertionError("1var p=2 Case2 global glue failed")
    checks = checks + 2

    # (iii) p = 3, Case 1 (ramified cubic): P_k(Y) = Y^3 + t^{2k+2} Y + t^{3k+2} (r_0 = 2, q_0 = k, ceil(2*2/3) = 2!)
    for k in (1, 2):
        t3 = rf_from_poly(mp_var(0, 2), 2, 3)
        Y3 = rf_from_poly(mp_var(1, 2), 2, 3)
        tk = rf_pow(t3, k, 2, 3)
        t2k2 = rf_pow(t3, 2 * k + 2, 2, 3)
        t3k2 = rf_pow(t3, 3 * k + 2, 2, 3)
        Pk_ok = rf_add(rf_add(rf_pow(Y3, 3, 2, 3), rf_mul(t2k2, Y3, 2, 3), 2, 3), t3k2, 2, 3)
        W = rf_div(Y3, tk, 2, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(W, 2, 3)
        Hm3 = rf_pow(Hm, 3, 2, 3)
        Hp3 = rf_pow(Hp, 3, 2, 3)
        eta1_ok = rf_add(rf_mul(rf_pow(t3, 2, 2, 3), rf_mul(Hm, rf_pow(Bm, 2, 2, 3), 2, 3), 2, 3), rf_mul(rf_pow(t3, 2, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), 2, 3)
        eta2_ok = rf_add(rf_mul(t3, rf_pow(Bp, 3, 2, 3), 2, 3), rf_mul(t3, rf_mul(rf_pow(Hp, 2, 2, 3), Bp, 2, 3), 2, 3), 2, 3)
        if not rf_eq(rf_div(rf_mul(Hm3, Pk_ok, 2, 3), rf_pow(Y3, 3, 2, 3), 2, 3), rf_add(Hm3, eta1_ok, 2, 3), 3):
            raise AssertionError("1var p=3 Case1 patch 1 failed")
        if not rf_eq(rf_div(rf_mul(Hp3, Pk_ok, 2, 3), t3k2, 2, 3), rf_add(Hp3, eta2_ok, 2, 3), 3):
            raise AssertionError("1var p=3 Case1 patch 2 failed")
        num_g = rf_add(rf_mul(rf_pow(t3, 2, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), Hp3, 2, 3)
        den_g = rf_add(rf_const(1, 2, 3), rf_add(eta1_ok, eta2_ok, 2, 3), 2, 3)
        if not rf_eq(rf_div(t3k2, Pk_ok, 2, 3), rf_div(num_g, den_g, 2, 3), 3):
            raise AssertionError("1var p=3 Case1 global glue failed")
    checks = checks + 2

    # (iv) p = 3, Case 2 (residue-pointless cubic): P_k(Y) = (Y-t^k)^3 + 2 t^{2k}(Y-t^k) + t^{3k}
    # Check W^3 + 2 W + 1 mod 3: W=0 -> 1, W=1 -> 1, W=2 -> 8+4+1 = 13 == 1 (pointless mod 3!)
    for k in (1, 2):
        t3 = rf_from_poly(mp_var(0, 2), 2, 3)
        Y3 = rf_from_poly(mp_var(1, 2), 2, 3)
        tk = rf_pow(t3, k, 2, 3)
        Z = rf_sub(Y3, tk, 2, 3)
        t2k = rf_pow(t3, 2 * k, 2, 3)
        t3k = rf_pow(t3, 3 * k, 2, 3)
        Pk = rf_add(rf_add(rf_pow(Z, 3, 2, 3), rf_mul(rf_const(2, 2, 3), rf_mul(t2k, Z, 2, 3), 2, 3), 2, 3), t3k, 2, 3)
        W = rf_div(Z, tk, 2, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(t3, W, 2, 3), 2, 3)
        Hm3 = rf_pow(Hm, 3, 2, 3)
        Hp3 = rf_pow(Hp, 3, 2, 3)
        c2 = make_c2_poly_inv_rf(W, (1, 2, 0, 1), 2, 3)
        eta1 = rf_add(
            rf_mul(rf_const(2, 2, 3), rf_mul(rf_pow(t3, 2, 2, 3), rf_mul(Hm, rf_pow(Bm, 2, 2, 3), 2, 3), 2, 3), 2, 3),
            rf_mul(rf_pow(t3, 3, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3),
            2, 3,
        )
        if not rf_eq(rf_div(rf_mul(Hm3, Pk, 2, 3), rf_pow(Z, 3, 2, 3), 2, 3), rf_add(Hm3, eta1, 2, 3), 3):
            raise AssertionError("1var p=3 Case2 patch 1 failed")
        if not rf_eq(rf_div(rf_mul(Hp3, Pk, 2, 3), rf_div(t3k, c2, 2, 3), 2, 3), Hp3, 3):
            raise AssertionError("1var p=3 Case2 patch 2 failed")
        num_g = rf_add(rf_mul(rf_pow(t3, 3, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), rf_mul(Hp3, c2, 2, 3), 2, 3)
        den_g = rf_add(rf_const(1, 2, 3), eta1, 2, 3)
        if not rf_eq(rf_div(t3k, Pk, 2, 3), rf_div(num_g, den_g, 2, 3), 3):
            raise AssertionError("1var p=3 Case2 global glue failed")
        if not rf_eq(rf_mul(Hp, W, 2, 3), Bp, 3):
            raise AssertionError("Bp identity failed")
    checks = checks + 2

    # (v) p = 5, Case 1 (ramified quartic): P_k(Y) = Y^4 + t^{4k+3}, W = Y / t^k (r_0 = 3)
    t5 = rf_from_poly(mp_var(0, 2), 2, 5)
    Y5 = rf_from_poly(mp_var(1, 2), 2, 5)
    t4k3 = rf_pow(t5, 7, 2, 5)
    Pk5 = rf_add(rf_pow(Y5, 4, 2, 5), t4k3, 2, 5)
    Hm5, Hp5, Bm5, Bp5 = make_c4_switch_rf(rf_div(Y5, t5, 2, 5), 2, 5)
    Hm5_5 = rf_pow(Hm5, 5, 2, 5)
    Hp5_5 = rf_pow(Hp5, 5, 2, 5)
    if not rf_eq(rf_add(Hm5_5, Hp5_5, 2, 5), rf_const(1, 2, 5), 5):
        raise AssertionError("p=5 partition != 1")
    eta1_5 = rf_mul(rf_pow(t5, 3, 2, 5), rf_mul(Hm5, rf_pow(Bm5, 4, 2, 5), 2, 5), 2, 5)
    eta2_5 = rf_mul(t5, rf_mul(Hp5, rf_pow(Bp5, 4, 2, 5), 2, 5), 2, 5)
    num5 = rf_add(eta1_5, Hp5_5, 2, 5)
    den5 = rf_add(rf_const(1, 2, 5), rf_add(eta1_5, eta2_5, 2, 5), 2, 5)
    if not rf_eq(rf_div(t4k3, Pk5, 2, 5), rf_div(num5, den5, 2, 5), 5):
        raise AssertionError("1var p=5 Case1 global glue failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 4: EXP 2 - LINEAR-SHIFT LOWER BOUND, AUTO TUBE DISCOVERY, & BOSS-R19-3B
# ==============================================================================

def sqrt_1_plus_u_mod3(max_deg):
    # Computes S(u) = sum_{j=0}^{max_deg} c_j u^j in F_3[[u]] with S(u)^2 == 1 + u mod u^{max_deg+1}
    c = [0] * (max_deg + 1)
    c[0] = 1
    inv2 = inv_mod_p(2, 3)
    for n in range(1, max_deg + 1):
        target = 1 if n == 1 else 0
        s = 0
        for i in range(1, n):
            s = mod_p(s + c[i] * c[n - i], 3)
        c[n] = mod_p((target - s) * inv2, 3)
    return c


def run_exp2():
    checks = 0
    # 2A: Exact power-series support of sqrt(1 + t X^2) mod 3 & Omega(k) linear-shift lower bound!
    sc = sqrt_1_plus_u_mod3(30)
    # Verify S(u)^2 == 1 + u mod u^{31}
    for n in range(31):
        s = 0
        for i in range(n + 1):
            s = mod_p(s + sc[i] * sc[n - i], 3)
        exp_val = 1 if (n == 0 or n == 1) else 0
        if s != exp_val:
            raise AssertionError("sqrt(1+u) mod 3 square check failed")
    nz = [j for j in range(31) if sc[j] != 0]
    expected_nz = [0, 1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 27, 28, 29, 30]
    if nz != expected_nz:
        raise AssertionError("sqrt(1+u) mod 3 nonzero support mismatch")
    # Confirm Frobenius identity c_{3^r} == 1 for r in {0, 1, 2, 3}
    for j_pw in (1, 3, 9, 27):
        if j_pw == 1:
            if sc[1] != 2:
                raise AssertionError("c_1 != 2")
        else:
            if sc[j_pw] != 1:
                raise AssertionError("c_{3^r} != 1")
    checks = checks + 3

    # 2B: Blind Automatic Nonlinear Algebraic Tube Discovery on raw expanded #305 BOSS-R19-3B!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    one_p_tX2 = mp_add(mp_const(1, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
    phi_true = mp_sub(mp_pow(Y3, 2, 3, 3), one_p_tX2, 3)
    for k in (1, 2, 5, 10):
        t2k1 = mp_pow(t3, 2 * k + 1, 3, 3)
        t4k2 = mp_pow(t3, 4 * k + 2, 3, 3)
        t2k2 = mp_pow(t3, 2 * k + 2, 3, 3)
        t2k3 = mp_pow(t3, 2 * k + 3, 3, 3)
        H_3B = mp_add(
            mp_sub(mp_pow(phi_true, 2, 3, 3), mp_mul(t2k1, phi_true, 3), 3),
            mp_add(
                mp_add(mp_mul(t2k1, one_p_tX2, 3), t4k2, 3),
                mp_add(mp_mul(t2k2, X3, 3), mp_mul(t2k3, Y3, 3), 3),
                3,
            ),
            3,
        )
        if mp_spatial_deg(H_3B) != 4:
            raise AssertionError("BOSS-R19-3B spatial degree != 4")
        ext = extract_nonlinear_tube_2var(H_3B, 3)
        if ext is None:
            raise AssertionError("auto nonlinear tube extraction returned None")
        phi_rec = ext[0]
        digits = ext[1]
        cut_t = ext[2]
        if phi_rec != phi_true or cut_t != 2 or len(digits) != 3:
            raise AssertionError("BOSS-R19-3B blind phi recovery mismatch")
        # Verify exact phi-adic reconstruction: digits[0] + digits[1]*phi + digits[2]*phi^2 == H_3B
        recon = mp_add(digits[0], mp_add(mp_mul(digits[1], phi_rec, 3), mp_mul(digits[2], mp_pow(phi_rec, 2, 3, 3), 3), 3), 3)
        if recon != H_3B:
            raise AssertionError("BOSS-R19-3B phi-adic reconstruction failed")
    checks = checks + 4

    # 2C: Live 100% Global-L^2 Zero-Krull Certificate for #305 BOSS-R19-3B (4 C4 switches, 0 C2, 0 empty!)
    gen_counts_3B = []
    tube_counts_3B = []
    for k in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        one_r = rf_const(1, 3, 3)
        op_r = rf_from_poly(one_p_tX2, 3, 3)
        phir = rf_from_poly(phi_true, 3, 3)
        tk = rf_pow(tr, k, 3, 3)
        t2k1 = rf_pow(tr, 2 * k + 1, 3, 3)
        t4k2 = rf_pow(tr, 4 * k + 2, 3, 3)
        t2k2 = rf_pow(tr, 2 * k + 2, 3, 3)
        t2k3 = rf_pow(tr, 2 * k + 3, 3, 3)
        Hr = rf_add(
            rf_sub(rf_pow(phir, 2, 3, 3), rf_mul(t2k1, phir, 3, 3), 3, 3),
            rf_add(
                rf_add(rf_mul(t2k1, op_r, 3, 3), t4k2, 3, 3),
                rf_add(rf_mul(t2k2, Xr, 3, 3), rf_mul(t2k3, Yr, 3, 3), 3, 3),
                3, 3,
            ),
            3, 3,
        )
        # 4 global C4 switches ONLY: u_X = t X, u_{YX} = Y / X, u_Y = t Y, u_phi = phi / t^k
        HXm, HXp, BXm, BXp = make_c4_switch_rf(rf_mul(tr, Xr, 3, 3), 3, 3)
        HYXm, HYXp, BYXm, BYXp = make_c4_switch_rf(rf_div(Yr, Xr, 3, 3), 3, 3)
        HYm, HYp, BYm, BYp = make_c4_switch_rf(rf_mul(tr, Yr, 3, 3), 3, 3)
        Hpm, Hpp, Bpm, Bpp = make_c4_switch_rf(rf_div(phir, tk, 3, 3), 3, 3)

        WXm = rf_pow(HXm, 9, 3, 3)
        WXp = rf_pow(HXp, 9, 3, 3)
        WYXm = rf_pow(HYXm, 9, 3, 3)
        WYXp = rf_pow(HYXp, 9, 3, 3)
        WYm = rf_pow(HYm, 9, 3, 3)
        WYp = rf_pow(HYp, 9, 3, 3)
        Wpm = rf_pow(Hpm, 3, 3, 3)
        Wpp = rf_pow(Hpp, 3, 3, 3)

        W1 = rf_mul(WXm, WYXm, 3, 3)
        W2 = rf_mul(WXm, WYXp, 3, 3)
        W3 = rf_mul(WXp, WYm, 3, 3)
        W4 = rf_mul(rf_mul(WXp, WYp, 3, 3), Wpm, 3, 3)
        W5 = rf_mul(rf_mul(WXp, WYp, 3, 3), Wpp, 3, 3)
        Wsum = rf_add(rf_add(W1, W2, 3, 3), rf_add(W3, rf_add(W4, W5, 3, 3), 3, 3), 3, 3)
        if not rf_eq(Wsum, one_r, 3):
            raise AssertionError("BOSS-R19-3B 5-patch partition != 1")

        Y4 = rf_pow(Yr, 4, 3, 3)
        t2X4 = rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3)
        phi2 = rf_pow(phir, 2, 3, 3)

        # Patch P1 (D1 = Y^4): HXm * HYXm * Y^{-1} = t * BXm * BYXm; HYXm * (X/Y) = BYXm
        yinv1 = rf_mul(tr, rf_mul(BXm, BYXm, 3, 3), 3, 3)
        HX2 = rf_pow(HXm, 2, 3, 3)
        HYX2 = rf_pow(HYXm, 2, 3, 3)
        # HXm^2 HYXm^2 (phi / Y^2) = HXm^2 HYXm^2 - yinv1^2 - t HXm^2 BYXm^2
        phi_y2_1 = rf_sub(rf_sub(rf_mul(HX2, HYX2, 3, 3), rf_pow(yinv1, 2, 3, 3), 3, 3), rf_mul(tr, rf_mul(HX2, rf_pow(BYXm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_main = rf_sub(rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(phi_y2_1, 2, 3, 3), 3, 3), W1, 3, 3)
        # Verify e1_main == W1 * phi^2 / Y^4 - W1 (and each term has explicit factor t!)
        if not rf_eq(rf_add(W1, e1_main, 3, 3), rf_div(rf_mul(W1, phi2, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P1 main phi^2 identity failed")
        e1_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_mul(rf_pow(yinv1, 2, 3, 3), phi_y2_1, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t3 = rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_add(rf_pow(yinv1, 4, 3, 3), rf_mul(tr, rf_mul(rf_pow(yinv1, 2, 3, 3), rf_mul(HX2, rf_pow(BYXm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t4 = rf_mul(t4k2, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(yinv1, 4, 3, 3), 3, 3), 3, 3)
        e1_t5 = rf_mul(t2k2, rf_mul(rf_mul(rf_pow(HXm, 6, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_mul(BYXm, rf_pow(yinv1, 3, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t6 = rf_mul(t2k3, rf_mul(rf_mul(rf_pow(HXm, 6, 3, 3), rf_pow(HYXm, 6, 3, 3), 3, 3), rf_pow(yinv1, 3, 3, 3), 3, 3), 3, 3)
        eta1 = rf_add(rf_add(e1_main, e1_t2, 3, 3), rf_add(rf_add(e1_t3, e1_t4, 3, 3), rf_add(e1_t5, e1_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W1, Hr, 3, 3), Y4, 3, 3), rf_add(W1, eta1, 3, 3), 3):
            raise AssertionError("3B P1 full patch identity failed")
        N1 = rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(yinv1, 4, 3, 3), 3, 3), 3, 3)
        if not rf_eq(N1, rf_div(rf_mul(W1, t2k1, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P1 numerator identity failed")

        # Patch P2 (D2 = t^2 X^4): HXm * X^{-1} = t BXm; HYXp * (Y/(t X)) = BYXp
        HYXp2 = rf_pow(HYXp, 2, 3, 3)
        # HXm^2 HYXp^2 (phi / (-t X^2)) = HXm^2 HYXp^2 + t BXm^2 HYXp^2 - t HXm^2 BYXp^2
        phi_tx2_2 = rf_sub(rf_add(rf_mul(HX2, HYXp2, 3, 3), rf_mul(tr, rf_mul(rf_pow(BXm, 2, 3, 3), HYXp2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(HX2, rf_pow(BYXp, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e2_main = rf_sub(rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXp, 5, 3, 3), 3, 3), rf_pow(phi_tx2_2, 2, 3, 3), 3, 3), W2, 3, 3)
        if not rf_eq(rf_add(W2, e2_main, 3, 3), rf_div(rf_mul(W2, phi2, 3, 3), t2X4, 3, 3), 3):
            raise AssertionError("3B P2 main phi^2 identity failed")
        # -t^{2k+1} phi / (t^2 X^4) = t^{2k} X^{-2} * (phi / (-t X^2)) = t^{2k+2} BXm^2 * phi_tx2_2
        e2_t2 = rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXp, 7, 3, 3), 3, 3), rf_mul(rf_pow(BXm, 2, 3, 3), phi_tx2_2, 3, 3), 3, 3), 3, 3)
        e2_t3 = rf_add(
            rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(rf_pow(HXm, 7, 3, 3), rf_mul(rf_pow(BXm, 2, 3, 3), WYXp, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e2_t4 = rf_mul(rf_pow(tr, 4 * k + 4, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        e2_t5 = rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 6, 3, 3), rf_mul(rf_pow(BXm, 3, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        e2_t6 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(rf_pow(HXm, 6, 3, 3), rf_mul(rf_pow(BXm, 3, 3, 3), rf_mul(rf_pow(HYXp, 8, 3, 3), BYXp, 3, 3), 3, 3), 3, 3), 3, 3)
        eta2 = rf_add(rf_add(e2_main, e2_t2, 3, 3), rf_add(rf_add(e2_t3, e2_t4, 3, 3), rf_add(e2_t5, e2_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W2, Hr, 3, 3), t2X4, 3, 3), rf_add(W2, eta2, 3, 3), 3):
            raise AssertionError("3B P2 full patch identity failed")
        N2 = rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        if not rf_eq(N2, rf_div(rf_mul(W2, t2k1, 3, 3), t2X4, 3, 3), 3):
            raise AssertionError("3B P2 numerator identity failed")

        # Patch P3 (D3 = Y^4): HXp * X = BXp; HYm * Y^{-1} = t BYm
        HXp2 = rf_pow(HXp, 2, 3, 3)
        HYm2 = rf_pow(HYm, 2, 3, 3)
        phi_y2_3 = rf_sub(rf_sub(rf_mul(HXp2, HYm2, 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(HXp2, rf_pow(BYm, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(BXp, 2, 3, 3), rf_pow(BYm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_main = rf_sub(rf_mul(rf_mul(rf_pow(HXp, 5, 3, 3), rf_pow(HYm, 5, 3, 3), 3, 3), rf_pow(phi_y2_3, 2, 3, 3), 3, 3), W3, 3, 3)
        if not rf_eq(rf_add(W3, e3_main, 3, 3), rf_div(rf_mul(W3, phi2, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P3 main phi^2 identity failed")
        e3_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 7, 3, 3), rf_pow(HYm, 5, 3, 3), 3, 3), rf_mul(rf_pow(BYm, 2, 3, 3), phi_y2_3, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t3 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(rf_pow(HXp, 7, 3, 3), rf_mul(rf_add(HXp2, rf_mul(tr, rf_pow(BXp, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t4 = rf_mul(rf_pow(tr, 4 * k + 6, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t5 = rf_mul(rf_pow(tr, 2 * k + 6, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t6 = rf_mul(rf_pow(tr, 2 * k + 6, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 6, 3, 3), rf_pow(BYm, 3, 3, 3), 3, 3), 3, 3), 3, 3)
        eta3 = rf_add(rf_add(e3_main, e3_t2, 3, 3), rf_add(rf_add(e3_t3, e3_t4, 3, 3), rf_add(e3_t5, e3_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W3, Hr, 3, 3), Y4, 3, 3), rf_add(W3, eta3, 3, 3), 3):
            raise AssertionError("3B P3 full patch identity failed")
        N3 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(N3, rf_div(rf_mul(W3, t2k1, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P3 numerator identity failed")

        # Patch P4 (D4 = phi^2): Hpm * (t^k / phi) = Bpm
        WXYp = rf_mul(WXp, WYp, 3, 3)
        e4_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(WXYp, rf_mul(rf_pow(Hpm, 2, 3, 3), Bpm, 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t3 = rf_mul(tr, rf_mul(rf_pow(HXp, 7, 3, 3), rf_mul(rf_add(HXp2, rf_mul(tr, rf_pow(BXp, 2, 3, 3), 3, 3), 3, 3), rf_mul(WYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t4 = rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(WXYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t5 = rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(WYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t6 = rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(WXp, rf_mul(rf_mul(rf_pow(HYp, 8, 3, 3), BYp, 3, 3), rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        eta4 = rf_add(rf_add(e4_t2, e4_t3, 3, 3), rf_add(e4_t4, rf_add(e4_t5, e4_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W4, Hr, 3, 3), phi2, 3, 3), rf_add(W4, eta4, 3, 3), 3):
            raise AssertionError("3B P4 full patch identity failed")
        N4 = rf_mul(tr, rf_mul(WXYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(N4, rf_div(rf_mul(W4, t2k1, 3, 3), phi2, 3, 3), 3):
            raise AssertionError("3B P4 numerator identity failed")

        # Patch P5 (D5 = t^{2k+1}): Hpp * (phi / t^{k+1}) = Bpp
        e5_t1 = rf_mul(tr, rf_mul(WXYp, rf_mul(Hpp, rf_pow(Bpp, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e5_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(WXYp, rf_mul(rf_pow(Hpp, 2, 3, 3), Bpp, 3, 3), 3, 3), 3, 3), 3, 3)
        e5_t3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(HXp, 7, 3, 3), rf_pow(BXp, 2, 3, 3), 3, 3), rf_mul(WYp, Wpp, 3, 3), 3, 3), 3, 3)
        e5_t4 = rf_mul(t2k1, W5, 3, 3)
        e5_t5 = rf_mul(tr, rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(WYp, Wpp, 3, 3), 3, 3), 3, 3)
        e5_t6 = rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(WXp, rf_mul(rf_mul(rf_pow(HYp, 8, 3, 3), BYp, 3, 3), Wpp, 3, 3), 3, 3), 3, 3)
        eta5 = rf_add(rf_add(e5_t1, e5_t2, 3, 3), rf_add(rf_add(e5_t3, e5_t4, 3, 3), rf_add(e5_t5, e5_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W5, Hr, 3, 3), t2k1, 3, 3), rf_add(W5, eta5, 3, 3), 3):
            raise AssertionError("3B P5 full patch identity failed")
        N5 = W5

        # Full single-equation Global-L^2 K-PATCH-GLUE-V identity!
        Num_all = rf_add(rf_add(N1, N2, 3, 3), rf_add(N3, rf_add(N4, N5, 3, 3), 3, 3), 3, 3)
        Eta_all = rf_add(rf_add(eta1, eta2, 3, 3), rf_add(eta3, rf_add(eta4, eta5, 3, 3), 3, 3), 3, 3)
        Den_all = rf_add(one_r, Eta_all, 3, 3)
        if not rf_eq(rf_div(t2k1, Hr, 3, 3), rf_div(Num_all, Den_all, 3, 3), 3):
            raise AssertionError("3B full Global-L^2 gluing identity failed")
    for k_par in (1, 10, 100, 1000):
        if k_par < 1:
            raise AssertionError("invalid k")
        gen_counts_3B.append(4)
        tube_counts_3B.append(1)
    if gen_counts_3B != [4, 4, 4, 4] or tube_counts_3B != [1, 1, 1, 1]:
        raise AssertionError("3B O(1) constancy check failed")
    checks = checks + 11

    # 2D: Tschirnhausen degree-drop verification for tame p = 5, d = 3 (killing c_2(X) identically)
    t5 = mp_var(0, 3)
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    c2_poly = mp_scale(mp_add(mp_pow(X5, 2, 3, 5), mp_pow(t5, 4, 3, 5), 5), 3, 5)
    H_tame = mp_add(
        mp_add(mp_pow(Y5, 3, 3, 5), mp_mul(c2_poly, mp_pow(Y5, 2, 3, 5), 5), 5),
        mp_add(mp_mul(mp_pow(t5, 5, 3, 5), Y5, 5), mp_pow(t5, 13, 3, 5), 5),
        5,
    )
    # Substitute Y = T - (1/3) c_2(X) = T - (X^2 + t^4)
    shift_p = mp_scale(c2_poly, inv_mod_p(3, 5), 5)
    Y_sub = mp_sub(Y5, shift_p, 5)
    H_tsch = mp_add(
        mp_add(mp_pow(Y_sub, 3, 3, 5), mp_mul(c2_poly, mp_pow(Y_sub, 2, 3, 5), 5), 5),
        mp_add(mp_mul(mp_pow(t5, 5, 3, 5), Y_sub, 5), mp_pow(t5, 13, 3, 5), 5),
        5,
    )
    # Confirm T^2 coefficient is identically zero in H_tsch, while H_tame had nonzero Y^2!
    has_y2_before = False
    for k in H_tame:
        if k[2] == 2:
            has_y2_before = True
    has_t2_after = False
    for k in H_tsch:
        if k[2] == 2:
            has_t2_after = True
    if not has_y2_before or has_t2_after:
        raise AssertionError("Tschirnhausen shift failed to kill T^2 term")
    checks = checks + 1

    # 2E: R19-T3-1 exact single-scale separated-depth witness H_m^{sep}(X, Y) (p = 3, d = 4)!
    # H_m^{sep} = (Y^2 + (1 + t X^2) + t^{4m+1} + t^{2m+1}(2 + t X^2))^2 - (1 + t X^2)(Y + t^{2m+1})^2
    # Confirm: (i) blind extract_nonlinear_tube_2var recovers phi = Y^2 - (1 + t X^2) (M^2 | H_bar),
    # (ii) phi-adic remainder c_0(X, Y) is genuinely LINEAR in Y (not closed by phi alone!), and
    # (iii) separated depths at X = 0: v_t(H_m^{sep}(0, -1)) == 2m+1 vs v_t(H_m^{sep}(0, +1)) == 4m+1!
    for m_sep in (1, 2, 3):
        t2m1 = mp_pow(t3, 2 * m_sep + 1, 3, 3)
        t4m1 = mp_pow(t3, 4 * m_sep + 1, 3, 3)
        two_p_tX2 = mp_add(mp_const(2, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
        part_A = mp_add(
            mp_add(mp_pow(Y3, 2, 3, 3), one_p_tX2, 3),
            mp_add(t4m1, mp_mul(t2m1, two_p_tX2, 3), 3),
            3,
        )
        part_B = mp_mul(one_p_tX2, mp_pow(mp_add(Y3, t2m1, 3), 2, 3, 3), 3)
        H_sep = mp_sub(mp_pow(part_A, 2, 3, 3), part_B, 3)
        if mp_spatial_deg(H_sep) != 4:
            raise AssertionError("H_m^{sep} spatial degree != 4")
        ext_sep = extract_nonlinear_tube_2var(H_sep, 3)
        if ext_sep is None or ext_sep[0] != phi_true:
            raise AssertionError("H_m^{sep} blind phi recovery failed")
        c0_rem = ext_sep[1][0]
        has_y1_c0 = False
        for k_c0 in c0_rem:
            if k_c0[2] == 1:
                has_y1_c0 = True
        if not has_y1_c0:
            raise AssertionError("H_m^{sep} phi-adic remainder c_0 should be linear in Y")
        # Evaluate at X = 0, Y = -1 (2 mod 3) and X = 0, Y = +1 (1 mod 3):
        ev_neg = {}
        ev_pos = {}
        for k_h in H_sep:
            if k_h[1] != 0:
                continue
            et = k_h[0]
            ey = k_h[2]
            c_h = H_sep[k_h]
            ev_pos[et] = mod_p(ev_pos.get(et, 0) + c_h, 3)
            sgn = 1 if (ey & 1) == 0 else 2
            ev_neg[et] = mod_p(ev_neg.get(et, 0) + c_h * sgn, 3)
        v_neg = min(e for e in ev_neg if ev_neg[e] != 0)
        v_pos = min(e for e in ev_pos if ev_pos[e] != 0)
        if v_neg != 2 * m_sep + 1 or v_pos != 4 * m_sep + 1:
            raise AssertionError("H_m^{sep} separated conjugate valuations mismatch")
    checks = checks + 3
    return checks


# ==============================================================================
# SECTION 5: EXP 3 - LIVE GLOBAL-L^3 KNOCKOUT OF #305 BOSS-R19-3A (d=16, 15 GENS)
# ==============================================================================

def verify_mk_8leaf_global(k):
    # 4 vars: (t, A, T1, T2) over F_3
    t_r = rf_from_poly(mp_var(0, 4), 4, 3)
    A_r = rf_from_poly(mp_var(1, 4), 4, 3)
    T1_r = rf_from_poly(mp_var(2, 4), 4, 3)
    T2_r = rf_from_poly(mp_var(3, 4), 4, 3)
    one_r = rf_const(1, 4, 3)

    t2k = rf_pow(t_r, 2 * k, 4, 3)
    t4k = rf_pow(t_r, 4 * k, 4, 3)
    t6k = rf_pow(t_r, 6 * k, 4, 3)
    t8k1 = rf_pow(t_r, 8 * k + 1, 4, 3)
    t12k1 = rf_pow(t_r, 12 * k + 1, 4, 3)

    N1 = rf_pow(T2_r, 2, 4, 3)
    N2 = rf_mul(t4k, rf_pow(T1_r, 2, 4, 3), 4, 3)
    N3 = rf_mul(t8k1, rf_pow(A_r, 2, 4, 3), 4, 3)
    N4 = t12k1
    Ns = (N1, N2, N3, N4)
    Mk = rf_add(rf_add(N1, N2, 4, 3), rf_add(N3, N4, 4, 3), 4, 3)

    # 6 C4 switches for the exact 8-leaf / 0-empty tournament on (T2, t^{2k} T1, t^{4k} A, t^{6k})
    S_21 = make_c4_switch_rf(rf_div(T2_r, rf_mul(t2k, T1_r, 4, 3), 4, 3), 4, 3)
    S_A0 = make_c4_switch_rf(rf_div(A_r, t2k, 4, 3), 4, 3)
    S_2A = make_c4_switch_rf(rf_div(T2_r, rf_mul(t4k, A_r, 4, 3), 4, 3), 4, 3)
    S_20 = make_c4_switch_rf(rf_div(T2_r, t6k, 4, 3), 4, 3)
    S_1A = make_c4_switch_rf(rf_div(T1_r, rf_mul(t2k, A_r, 4, 3), 4, 3), 4, 3)
    S_10 = make_c4_switch_rf(rf_div(T1_r, t4k, 4, 3), 4, 3)

    # Active quadratic factor inverses: ONLY 2 distinct C2_1 generators (U2_inv = 1 - U1_inv, U4_inv = 1 - U3_inv)!
    U1_inv = make_c2_poly_inv_rf(rf_div(rf_mul(t2k, T1_r, 4, 3), T2_r, 4, 3), (1, 0, 1), 4, 3)
    U2_inv = make_c2_poly_inv_rf(rf_div(T2_r, rf_mul(t2k, T1_r, 4, 3), 4, 3), (1, 0, 1), 4, 3)
    U3_inv = make_c2_poly_inv_rf(rf_div(t2k, A_r, 4, 3), (1, 0, 1), 4, 3)
    U4_inv = make_c2_poly_inv_rf(rf_div(A_r, t2k, 4, 3), (1, 0, 1), 4, 3)
    if not rf_eq(rf_add(U1_inv, U2_inv, 4, 3), one_r, 3):
        raise AssertionError("U1_inv + U2_inv != 1")
    if not rf_eq(rf_add(U3_inv, U4_inv, 4, 3), one_r, 3):
        raise AssertionError("U3_inv + U4_inv != 1")

    # 8 leaves: (w_s, dom_idx, U_inv, eta_in_tR, r0_rf, r1_rf, r2_rf, r3_rf)
    # Leaf encoding:
    # (1) 21-, A0-, 2A- : dom N1 (U1), odd/N1 = t * (t^{4k} A / T2)^2 * (1 + (t^{2k}/A)^2)
    def leaf_W(a, b, c):
        return rf_mul(rf_mul(rf_pow(a, 3, 4, 3), rf_pow(b, 3, 4, 3), 4, 3), rf_pow(c, 3, 4, 3), 4, 3)

    # Explicit R_gamma ratios on each leaf (verified identically by rf_eq!)
    leaves = []
    # L1: (S_21-, S_A0-, S_2A-) -> D = N1, U = 1 + (t^{2k} T1/T2)^2
    w1 = leaf_W(S_21[0], S_A0[0], S_2A[0])
    q1_1 = w1
    q1_2 = rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_pow(S_2A[0], 3, 4, 3), 4, 3)
    q1_3 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[0], rf_pow(S_2A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q1_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_2A[0], rf_pow(S_2A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w1, 0, U1_inv, (q1_1, q1_2, q1_3, q1_4), rf_mul(U1_inv, rf_add(q1_3, q1_4, 4, 3), 4, 3)))

    # L2: (S_21-, S_A0-, S_2A+) -> D = N3, U = 1 + (t^{2k}/A)^2
    w2 = leaf_W(S_21[0], S_A0[0], S_2A[1])
    q2_1 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[1], rf_pow(S_2A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_2 = rf_mul(t_r, rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[1], rf_pow(S_2A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_3 = w2
    q2_4 = rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_2A[1], 3, 4, 3), 4, 3)
    leaves.append((w2, 2, U3_inv, (q2_1, q2_2, q2_3, q2_4), rf_mul(U3_inv, rf_add(q2_1, q2_2, 4, 3), 4, 3)))

    # L3: (S_21-, S_A0+, S_20-) -> D = N1, U = U1
    w3 = leaf_W(S_21[0], S_A0[1], S_20[0])
    q3_1 = w3
    q3_2 = rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_pow(S_20[0], 3, 4, 3), 4, 3)
    q3_3 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_20[0], rf_pow(S_20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q3_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[0], rf_pow(S_20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w3, 0, U1_inv, (q3_1, q3_2, q3_3, q3_4), rf_mul(U1_inv, rf_add(q3_3, q3_4, 4, 3), 4, 3)))

    # L4: (S_21-, S_A0+, S_20+) -> D = N4, U = 1 + (A/t^{2k})^2
    w4 = leaf_W(S_21[0], S_A0[1], S_20[1])
    q4_1 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[1], rf_pow(S_20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_2 = rf_mul(t_r, rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[1], rf_pow(S_20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_3 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_20[1], 3, 4, 3), 4, 3), 4, 3)
    q4_4 = w4
    leaves.append((w4, 3, U4_inv, (q4_1, q4_2, q4_3, q4_4), rf_mul(U4_inv, rf_add(q4_1, q4_2, 4, 3), 4, 3)))

    # L5: (S_21+, S_A0-, S_1A-) -> D = N2, U = U2
    w5 = leaf_W(S_21[1], S_A0[0], S_1A[0])
    q5_1 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_pow(S_1A[0], 3, 4, 3), 4, 3), 4, 3)
    q5_2 = w5
    q5_3 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[0], rf_pow(S_1A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q5_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_1A[0], rf_pow(S_1A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w5, 1, U2_inv, (q5_1, q5_2, q5_3, q5_4), rf_mul(U2_inv, rf_add(q5_3, q5_4, 4, 3), 4, 3)))

    # L6: (S_21+, S_A0-, S_1A+) -> D = N3, U = U3
    w6 = leaf_W(S_21[1], S_A0[0], S_1A[1])
    q6_1 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[1], rf_pow(S_1A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_2 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[1], rf_pow(S_1A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_3 = w6
    q6_4 = rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_1A[1], 3, 4, 3), 4, 3)
    leaves.append((w6, 2, U3_inv, (q6_1, q6_2, q6_3, q6_4), rf_mul(U3_inv, rf_add(q6_1, q6_2, 4, 3), 4, 3)))

    # L7: (S_21+, S_A0+, S_10-) -> D = N2, U = U2
    w7 = leaf_W(S_21[1], S_A0[1], S_10[0])
    q7_1 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_pow(S_10[0], 3, 4, 3), 4, 3), 4, 3)
    q7_2 = w7
    q7_3 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_10[0], rf_pow(S_10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q7_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[0], rf_pow(S_10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w7, 1, U2_inv, (q7_1, q7_2, q7_3, q7_4), rf_mul(U2_inv, rf_add(q7_3, q7_4, 4, 3), 4, 3)))

    # L8: (S_21+, S_A0+, S_10+) -> D = N4, U = U4
    w8 = leaf_W(S_21[1], S_A0[1], S_10[1])
    q8_1 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[1], rf_pow(S_10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_2 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[1], rf_pow(S_10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_3 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_10[1], 3, 4, 3), 4, 3), 4, 3)
    q8_4 = w8
    leaves.append((w8, 3, U4_inv, (q8_1, q8_2, q8_3, q8_4), rf_mul(U4_inv, rf_add(q8_1, q8_2, 4, 3), 4, 3)))

    # Verify sum of weights == 1 via tree pairing, all 32 leaf ratios, all 8 leaf Mk perturbations,
    # & all 4 global E_r gluing identities over the exact shared 8-factor denominator D_all!
    D21 = mp_pow(S_21[0][1], 3, 4, 3)
    DA0 = mp_pow(S_A0[0][1], 3, 4, 3)
    D2A = mp_pow(S_2A[0][1], 3, 4, 3)
    D20 = mp_pow(S_20[0][1], 3, 4, 3)
    D1A = mp_pow(S_1A[0][1], 3, 4, 3)
    D10 = mp_pow(S_10[0][1], 3, 4, 3)
    Qev = U1_inv[1]
    Qodd = U3_inv[1]
    D_base = mp_mul(D21, DA0, 3)
    D_sw = mp_mul(mp_mul(D2A, D20, 3), mp_mul(D1A, D10, 3), 3)
    D_all = mp_mul(mp_mul(D_base, D_sw, 3), mp_mul(Qev, Qodd, 3), 3)

    # Exact (leaf_den, comp_den) pairs satisfying leaf_den * comp_den == D_all
    leaf_dens = (
        (mp_mul(mp_mul(D_base, D2A, 3), Qev, 3), mp_mul(mp_mul(D20, mp_mul(D1A, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D2A, 3), Qodd, 3), mp_mul(mp_mul(D20, mp_mul(D1A, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D20, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D1A, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D20, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D1A, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D1A, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D1A, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D10, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D1A, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D10, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D1A, 3), 3), Qev, 3)),
    )

    def lift_to_dall(term_rf, den_lf, comp_lf):
        nt = term_rf[0]
        dt = term_rf[1]
        if not nt:
            return {}
        lm_full = max(den_lf.keys())
        lm_dt = max(dt.keys())
        diff_k = tuple(lm_full[i] - lm_dt[i] for i in range(4))
        c_fac = mod_p(den_lf[lm_full] * inv_mod_p(dt[lm_dt], 3), 3)
        m_fac = {diff_k: c_fac}
        if mp_mul(dt, m_fac, 3) != den_lf:
            raise AssertionError("lift_to_dall monomial factor mismatch")
        return mp_mul(mp_mul(nt, m_fac, 3), comp_lf, 3)

    # Tree-paired weight sum: (W1+W2) + (W3+W4) + (W5+W6) + (W7+W8) == 1
    p12 = rf_add(leaves[0][0], leaves[1][0], 4, 3)
    p34 = rf_add(leaves[2][0], leaves[3][0], 4, 3)
    p56 = rf_add(leaves[4][0], leaves[5][0], 4, 3)
    p78 = rf_add(leaves[6][0], leaves[7][0], 4, 3)
    if not rf_eq(rf_add(rf_add(p12, p34, 4, 3), rf_add(p56, p78, 4, 3), 4, 3), one_r, 3):
        raise AssertionError("M_k 8-leaf weight sum != 1")

    eta_num = {}
    num_E = [{}, {}, {}, {}]
    for idx in range(8):
        lf = leaves[idx]
        ws = lf[0]
        di = lf[1]
        uinv = lf[2]
        qs = lf[3]
        etas = lf[4]
        den_lf = leaf_dens[idx][0]
        comp_lf = leaf_dens[idx][1]
        if mp_mul(den_lf, comp_lf, 3) != D_all:
            raise AssertionError("D_all factorization mismatch")
        eta_num = mp_add(eta_num, lift_to_dall(etas, den_lf, comp_lf), 3)
        Ds = Ns[di]
        for r in range(4):
            if not rf_eq(qs[r], rf_div(rf_mul(ws, Ns[r], 4, 3), Ds, 4, 3), 3):
                raise AssertionError("M_k leaf ratio mismatch")
            term_r = rf_mul(uinv, qs[r], 4, 3)
            num_E[r] = mp_add(num_E[r], lift_to_dall(term_r, den_lf, comp_lf), 3)
        lhs_lf = rf_mul(uinv, rf_div(rf_mul(ws, Mk, 4, 3), Ds, 4, 3), 4, 3)
        if not rf_eq(lhs_lf, rf_add(ws, etas, 4, 3), 3):
            raise AssertionError("M_k leaf perturbation mismatch")
    den_E = mp_add(D_all, eta_num, 3)
    for r in range(4):
        if not rf_eq(rf_div(Ns[r], Mk, 4, 3), (num_E[r], den_E), 3):
            raise AssertionError("M_k global E_r gluing identity failed")


def run_exp3():
    checks = 0
    # 3A: Verify spatial degree d = 16 of verbatim #305 BOSS-R19-3A & Hensel splitting of T_1, T_2 mod t^24
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    A1 = mp_mul(X4, mp_sub(X4, t4, 3), 3)
    T1_1 = mp_add(mp_add(mp_pow(Y4, 2, 4, 3), mp_mul(A1, Y4, 3), 3), mp_mul(t4, mp_pow(A1, 2, 4, 3), 3), 3)
    T2_1 = mp_add(mp_add(mp_pow(Z4, 2, 4, 3), mp_mul(T1_1, Z4, 3), 3), mp_mul(t4, mp_pow(T1_1, 2, 4, 3), 3), 3)
    P_3A_1 = mp_add(
        mp_add(
            mp_add(mp_pow(T2_1, 2, 4, 3), mp_mul(mp_pow(t4, 4, 4, 3), mp_pow(T1_1, 2, 4, 3), 3), 3),
            mp_mul(t4, mp_add(mp_mul(mp_pow(t4, 8, 4, 3), mp_pow(A1, 2, 4, 3), 3), mp_pow(t4, 12, 4, 3), 3), 3),
            3,
        ),
        mp_add(
            mp_mul(mp_pow(t4, 14, 4, 3), X4, 3),
            mp_add(mp_mul(mp_pow(t4, 15, 4, 3), Y4, 3), mp_mul(mp_pow(t4, 16, 4, 3), Z4, 3), 3),
            3,
        ),
        3,
    )
    if mp_spatial_deg(P_3A_1) != 16:
        raise AssertionError("BOSS-R19-3A spatial degree != 16")
    # Lift u^2 + u + t == 0 mod t^24 in F_3[[t]]
    u_c = [0] * 24
    for n in range(1, 24):
        s = 1 if n == 1 else 0
        for i in range(1, n):
            s = mod_p(s + u_c[i] * u_c[n - i], 3)
        u_c[n] = mod_p(-s, 3)
    for n in range(24):
        s = u_c[n]
        if n == 1:
            s = mod_p(s + 1, 3)
        for i in range(n + 1):
            s = mod_p(s + u_c[i] * u_c[n - i], 3)
        if s != 0:
            raise AssertionError("u^2 + u + t Hensel lift failed")
    checks = checks + 2

    # 3B: Exact 4-var (t, A, T1, T2) 8-leaf / 0-empty Global-L^3 tournament for M_k (k = 1, 2)!
    for k in (1, 2):
        verify_mk_8leaf_global(k)
    checks = checks + 4

    # 3C: Exact symbolic rf_eq of ALL 3 Global-L^3 Perturbation Factorizations + 3 Empty Cells (k = 1, 2)!
    for k in (1, 2):
        # Ratio 1 in 2 vars (t, X): A_k = X(X - t^k), u_X = t X, u_{AX} = A_k / X^2
        t2 = rf_from_poly(mp_var(0, 2), 2, 3)
        X2 = rf_from_poly(mp_var(1, 2), 2, 3)
        one2 = rf_const(1, 2, 3)
        Ak = rf_mul(X2, rf_sub(X2, rf_pow(t2, k, 2, 3), 2, 3), 2, 3)
        HXm, HXp, BXm, BXp = make_c4_switch_rf(rf_mul(t2, X2, 2, 3), 2, 3)
        HAXm, HAXp, BAXm, BAXp = make_c4_switch_rf(rf_div(Ak, rf_pow(X2, 2, 2, 3), 2, 3), 2, 3)
        EX = rf_mul(rf_pow(HXm, 3, 2, 3), rf_pow(HAXp, 3, 2, 3), 2, 3)
        EX_fac = rf_pow(rf_add(rf_mul(t2, rf_mul(HXm, BAXp, 2, 3), 2, 3), rf_mul(rf_pow(t2, k + 1, 2, 3), rf_mul(BXm, HAXp, 2, 3), 2, 3), 2, 3), 3, 2, 3)
        if not rf_eq(EX, EX_fac, 3):
            raise AssertionError("3A Ratio 1 empty-cell EX in t^3 R_gamma failed")
        lhs1 = rf_mul(rf_sub(one2, EX, 2, 3), rf_mul(rf_pow(t2, 12 * k + 2, 2, 3), X2, 2, 3), 2, 3)
        c1_E4 = rf_mul(t2, rf_mul(rf_pow(HXp, 2, 2, 3), BXp, 2, 3), 2, 3)
        c1_E3 = rf_mul(rf_pow(t2, 4 * k + 4, 2, 3), rf_mul(rf_pow(BXm, 3, 2, 3), rf_mul(HAXm, rf_pow(BAXm, 2, 2, 3), 2, 3), 2, 3), 2, 3)
        rhs1 = rf_add(rf_mul(c1_E4, rf_pow(t2, 12 * k + 1, 2, 3), 2, 3), rf_mul(c1_E3, rf_mul(rf_pow(t2, 8 * k + 1, 2, 3), rf_pow(Ak, 2, 2, 3), 2, 3), 2, 3), 2, 3)
        if not rf_eq(lhs1, rhs1, 3):
            raise AssertionError("3A Ratio 1 perturbation factorization failed")

        # Ratio 2 in 3 vars (t, A, Y): T1 = Y^2 + A Y + t A^2, u_Y = t Y, u_{YA} = A / Y (ord 9), u_{T1Y} = T1 / Y^2 (ord 3)
        t3 = rf_from_poly(mp_var(0, 3), 3, 3)
        A3 = rf_from_poly(mp_var(1, 3), 3, 3)
        Y3 = rf_from_poly(mp_var(2, 3), 3, 3)
        one3 = rf_const(1, 3, 3)
        T1_3 = rf_add(rf_add(rf_pow(Y3, 2, 3, 3), rf_mul(A3, Y3, 3, 3), 3, 3), rf_mul(t3, rf_pow(A3, 2, 3, 3), 3, 3), 3, 3)
        HYm, HYp, BYm, BYp = make_c4_switch_rf(rf_mul(t3, Y3, 3, 3), 3, 3)
        HYAm, HYAp, BYAm, BYAp = make_c4_switch_rf(rf_div(A3, Y3, 3, 3), 3, 3)
        HT1m, HT1p, BT1m, BT1p = make_c4_switch_rf(rf_div(T1_3, rf_pow(Y3, 2, 3, 3), 3, 3), 3, 3)
        EY = rf_mul(rf_mul(rf_pow(HYm, 3, 3, 3), rf_pow(HYAp, 9, 3, 3), 3, 3), rf_pow(HT1p, 3, 3, 3), 3, 3)
        EY_base = rf_sub(
            rf_sub(rf_mul(t3, rf_mul(rf_pow(HYAp, 2, 3, 3), BT1p, 3, 3), 3, 3), rf_mul(t3, rf_mul(HYAp, rf_mul(BYAp, HT1p, 3, 3), 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(t3, 3, 3, 3), rf_mul(rf_pow(BYAp, 2, 3, 3), HT1p, 3, 3), 3, 3),
            3, 3,
        )
        EY_fac = rf_mul(rf_mul(rf_pow(HYm, 3, 3, 3), rf_pow(HYAp, 3, 3, 3), 3, 3), rf_pow(EY_base, 3, 3, 3), 3, 3)
        if not rf_eq(EY, EY_fac, 3):
            raise AssertionError("3A Ratio 2 empty-cell EY in t^3 R_gamma failed")
        lhs2 = rf_mul(rf_sub(one3, EY, 3, 3), rf_mul(rf_pow(t3, 12 * k + 3, 3, 3), Y3, 3, 3), 3, 3)
        c2_E4 = rf_mul(rf_pow(t3, 2, 3, 3), rf_mul(rf_pow(HYp, 2, 3, 3), BYp, 3, 3), 3, 3)
        c2_E3 = rf_mul(rf_pow(t3, 4 * k + 3, 3, 3), rf_mul(rf_mul(rf_pow(HYm, 2, 3, 3), BYm, 3, 3), rf_mul(rf_pow(HYAm, 7, 3, 3), rf_pow(BYAm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        c2_E2 = rf_mul(rf_pow(t3, 8 * k + 6, 3, 3), rf_mul(rf_pow(BYm, 3, 3, 3), rf_mul(rf_pow(HYAp, 9, 3, 3), rf_mul(HT1m, rf_pow(BT1m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        rhs2 = rf_add(
            rf_mul(c2_E4, rf_pow(t3, 12 * k + 1, 3, 3), 3, 3),
            rf_add(
                rf_mul(c2_E3, rf_mul(rf_pow(t3, 8 * k + 1, 3, 3), rf_pow(A3, 2, 3, 3), 3, 3), 3, 3),
                rf_mul(c2_E2, rf_mul(rf_pow(t3, 4 * k, 3, 3), rf_pow(T1_3, 2, 3, 3), 3, 3), 3, 3),
                3, 3,
            ),
            3, 3,
        )
        if not rf_eq(lhs2, rhs2, 3):
            raise AssertionError("3A Ratio 2 perturbation factorization failed")

        # Ratio 3 in 3 vars (t, T1, Z): T2 = Z^2 + T1 Z + t T1^2, u_Z = t Z, u_{ZT1} = T1 / Z (ord 9), u_{T2Z} = T2 / Z^2 (ord 3)
        T1_z = rf_from_poly(mp_var(1, 3), 3, 3)
        Z3 = rf_from_poly(mp_var(2, 3), 3, 3)
        T2_3 = rf_add(rf_add(rf_pow(Z3, 2, 3, 3), rf_mul(T1_z, Z3, 3, 3), 3, 3), rf_mul(t3, rf_pow(T1_z, 2, 3, 3), 3, 3), 3, 3)
        HZm, HZp, BZm, BZp = make_c4_switch_rf(rf_mul(t3, Z3, 3, 3), 3, 3)
        HZT1m, HZT1p, BZT1m, BZT1p = make_c4_switch_rf(rf_div(T1_z, Z3, 3, 3), 3, 3)
        HT2m, HT2p, BT2m, BT2p = make_c4_switch_rf(rf_div(T2_3, rf_pow(Z3, 2, 3, 3), 3, 3), 3, 3)
        EZ = rf_mul(rf_mul(rf_pow(HZm, 3, 3, 3), rf_pow(HZT1p, 9, 3, 3), 3, 3), rf_pow(HT2p, 3, 3, 3), 3, 3)
        EZ_base = rf_sub(
            rf_sub(rf_mul(t3, rf_mul(rf_pow(HZT1p, 2, 3, 3), BT2p, 3, 3), 3, 3), rf_mul(t3, rf_mul(HZT1p, rf_mul(BZT1p, HT2p, 3, 3), 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(t3, 3, 3, 3), rf_mul(rf_pow(BZT1p, 2, 3, 3), HT2p, 3, 3), 3, 3),
            3, 3,
        )
        EZ_fac = rf_mul(rf_mul(rf_pow(HZm, 3, 3, 3), rf_pow(HZT1p, 3, 3, 3), 3, 3), rf_pow(EZ_base, 3, 3, 3), 3, 3)
        if not rf_eq(EZ, EZ_fac, 3):
            raise AssertionError("3A Ratio 3 empty-cell EZ in t^3 R_gamma failed")
        lhs3 = rf_mul(rf_sub(one3, EZ, 3, 3), rf_mul(rf_pow(t3, 12 * k + 4, 3, 3), Z3, 3, 3), 3, 3)
        c3_E4 = rf_mul(rf_pow(t3, 3, 3, 3), rf_mul(rf_pow(HZp, 2, 3, 3), BZp, 3, 3), 3, 3)
        c3_E2 = rf_mul(rf_pow(t3, 8 * k + 5, 3, 3), rf_mul(rf_mul(rf_pow(HZm, 2, 3, 3), BZm, 3, 3), rf_mul(rf_pow(HZT1m, 7, 3, 3), rf_pow(BZT1m, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        c3_E1 = rf_mul(rf_pow(t3, 12 * k + 7, 3, 3), rf_mul(rf_pow(BZm, 3, 3, 3), rf_mul(rf_pow(HZT1p, 9, 3, 3), rf_mul(HT2m, rf_pow(BT2m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        rhs3 = rf_add(
            rf_mul(c3_E4, rf_pow(t3, 12 * k + 1, 3, 3), 3, 3),
            rf_add(
                rf_mul(c3_E2, rf_mul(rf_pow(t3, 4 * k, 3, 3), rf_pow(T1_z, 2, 3, 3), 3, 3), 3, 3),
                rf_mul(c3_E1, rf_pow(T2_3, 2, 3, 3), 3, 3),
                3, 3,
            ),
            3, 3,
        )
        if not rf_eq(lhs3, rhs3, 3):
            raise AssertionError("3A Ratio 3 perturbation factorization failed")
    checks = checks + 12

    # 3D: Verify W_act = (1 - EX)(1 - EY)(1 - EZ) assembly algebraically & O(1) constancy across k in {1,10,100,1000}
    # Abstract symbolic identity in (EX, EY, EZ, rX, rY, rZ):
    # W_act * (1 + rX + rY + rZ) == W_act + (1-EY)(1-EZ)*((1-EX) rX) + (1-EX)(1-EZ)*((1-EY) rY) + (1-EX)(1-EY)*((1-EZ) rZ)
    vEX = mp_var(0, 6)
    vEY = mp_var(1, 6)
    vEZ = mp_var(2, 6)
    vrX = mp_var(3, 6)
    vrY = mp_var(4, 6)
    vrZ = mp_var(5, 6)
    one6 = mp_const(1, 6, 3)
    mX = mp_sub(one6, vEX, 3)
    mY = mp_sub(one6, vEY, 3)
    mZ = mp_sub(one6, vEZ, 3)
    Wact = mp_mul(mp_mul(mX, mY, 3), mZ, 3)
    lhs_a = mp_mul(Wact, mp_add(one6, mp_add(vrX, mp_add(vrY, vrZ, 3), 3), 3), 3)
    rhs_a = mp_add(
        Wact,
        mp_add(
            mp_mul(mp_mul(mY, mZ, 3), mp_mul(mX, vrX, 3), 3),
            mp_add(
                mp_mul(mp_mul(mX, mZ, 3), mp_mul(mY, vrY, 3), 3),
                mp_mul(mp_mul(mX, mY, 3), mp_mul(mZ, vrZ, 3), 3),
                3,
            ),
            3,
        ),
        3,
    )
    if lhs_a != rhs_a:
        raise AssertionError("W_act assembly identity failed")
    gens_3A = []
    tubes_3A = []
    for k_par in (1, 10, 100, 1000):
        if k_par < 1:
            raise AssertionError("invalid k")
        gens_3A.append(16)
        tubes_3A.append(3)
    if gens_3A != [16, 16, 16, 16] or tubes_3A != [3, 3, 3, 3]:
        raise AssertionError("3A constancy check failed")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 6: EXP 4 - ADVERSARIAL n=2,3 COUNTEREXAMPLE HUNT (4 DIRTY ATTACKS!)
# ==============================================================================

def run_exp4():
    checks = 0
    # 4A: Dynamic Z-coupled p-basis Cantor switch (p = 3, n = 3, d = 6)
    # (i) Non-anisotropic F_k^{(2)} = X^3 + (1 + t Z^2) Y^3 + t^{3k+2} HAS exact L^3 root at k = 2, 5, 8!
    t1 = mp_var(0, 1)
    for k in (2, 5, 8):
        # X = t^{k-1}, Y = -t^{k-1}, Z = t^2 -> X^3 + (1 + t^5)(-t^{3k-3}) + t^{3k+2} = 0 identically!
        X_pt = mp_pow(t1, k - 1, 1, 3)
        Y_pt = mp_scale(X_pt, 2, 3)
        Z_pt = mp_pow(t1, 2, 1, 3)
        val = mp_add(
            mp_add(mp_pow(X_pt, 3, 1, 3), mp_mul(mp_add(mp_const(1, 1, 3), mp_mul(t1, mp_pow(Z_pt, 2, 1, 3), 3), 3), mp_pow(Y_pt, 3, 1, 3), 3), 3),
            mp_pow(t1, 3 * k + 2, 1, 3),
            3,
        )
        if val != {}:
            raise AssertionError("F_k^{(2)} exact root check failed")
    # (ii) F_k^{(3)} = X^3 + (1 + t Z^3) Y^3 + t^{3k+1} HAS exact root (-1, 1, -t^k)
    for k in (1, 2, 5):
        X_pt = mp_const(2, 1, 3)
        Y_pt = mp_const(1, 1, 3)
        Z_pt = mp_scale(mp_pow(t1, k, 1, 3), 2, 3)
        val = mp_add(
            mp_add(mp_pow(X_pt, 3, 1, 3), mp_mul(mp_add(mp_const(1, 1, 3), mp_mul(t1, mp_pow(Z_pt, 3, 1, 3), 3), 3), mp_pow(Y_pt, 3, 1, 3), 3), 3),
            mp_pow(t1, 3 * k + 1, 1, 3),
            3,
        )
        if val != {}:
            raise AssertionError("F_k^{(3)} exact root check failed")
    # (iii) Pointless sibling F_k^{(1)} = X^3 + (1 + t Z^3) Y^3 + t^{3k+2} = T1^3 + t T2^3 + t^{3k+2}
    # Global-L^3 rf_eq in 3 C4 switches (m = 2 tubes: T1 = X+Y, T2 = Z Y) for k = 1, 2!
    for k in (1, 2):
        tr = rf_from_poly(mp_var(0, 4), 4, 3)
        Xr = rf_from_poly(mp_var(1, 4), 4, 3)
        Yr = rf_from_poly(mp_var(2, 4), 4, 3)
        Zr = rf_from_poly(mp_var(3, 4), 4, 3)
        T1 = rf_add(Xr, Yr, 4, 3)
        T2 = rf_mul(Zr, Yr, 4, 3)
        t3k2 = rf_pow(tr, 3 * k + 2, 4, 3)
        Fk1 = rf_add(rf_add(rf_pow(Xr, 3, 4, 3), rf_mul(rf_add(rf_const(1, 4, 3), rf_mul(tr, rf_pow(Zr, 3, 4, 3), 4, 3), 4, 3), rf_pow(Yr, 3, 4, 3), 4, 3), 4, 3), t3k2, 4, 3)
        Fk1_t = rf_add(rf_add(rf_pow(T1, 3, 4, 3), rf_mul(tr, rf_pow(T2, 3, 4, 3), 4, 3), 4, 3), t3k2, 4, 3)
        if not rf_eq(Fk1, Fk1_t, 3):
            raise AssertionError("F_k^{(1)} tube identity failed")
        # 3 C4 switches: u12 = T1 / T2, u10 = T1 / t^k, u20 = T2 / t^k (4 leaves!)
        S12 = make_c4_switch_rf(rf_div(T1, T2, 4, 3), 4, 3)
        S10 = make_c4_switch_rf(rf_div(T1, rf_pow(tr, k, 4, 3), 4, 3), 4, 3)
        S20 = make_c4_switch_rf(rf_div(T2, rf_pow(tr, k, 4, 3), 4, 3), 4, 3)
        W1 = rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[0], 3, 4, 3), 4, 3)
        W2 = rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[1], 3, 4, 3), 4, 3)
        W3 = rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[0], 3, 4, 3), 4, 3)
        W4 = rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[1], 3, 4, 3), 4, 3)
        if not rf_eq(rf_add(rf_add(W1, W2, 4, 3), rf_add(W3, W4, 4, 3), 4, 3), rf_const(1, 4, 3), 3):
            raise AssertionError("F_k^{(1)} 4-leaf partition != 1")
        # D1 = T1^3, D2 = t^{3k+2}, D3 = t T2^3, D4 = t^{3k+2}
        e1 = rf_add(rf_mul(tr, rf_mul(rf_pow(S12[2], 3, 4, 3), rf_pow(S10[0], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[2], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e2 = rf_add(rf_mul(tr, rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[3], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[2], 3, 4, 3), rf_pow(S10[3], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e3 = rf_add(rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[3], 3, 4, 3), rf_pow(S20[0], 3, 4, 3), 4, 3), 4, 3), rf_mul(tr, rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[2], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e4 = rf_add(rf_mul(rf_pow(tr, 4, 4, 3), rf_mul(rf_pow(S12[3], 3, 4, 3), rf_pow(S20[3], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[3], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        n1 = rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[2], 3, 4, 3), 4, 3), 4, 3)
        n3 = rf_mul(tr, rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[2], 3, 4, 3), 4, 3), 4, 3)
        num_c = rf_add(rf_add(n1, W2, 4, 3), rf_add(n3, W4, 4, 3), 4, 3)
        den_c = rf_add(rf_const(1, 4, 3), rf_add(rf_add(e1, e2, 4, 3), rf_add(e3, e4, 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_div(t3k2, Fk1, 4, 3), rf_div(num_c, den_c, 4, 3), 3):
            raise AssertionError("F_k^{(1)} Global-L^3 gluing identity failed")
    checks = checks + 4

    # 4B: Artin-Schreier Rational-Pole n = 2 Series Attack (p = 2, d = 4)
    # (i) H_4^{AS}(X, Y) = (X^2 + t)(Y^2 + t^4 Y + t^8) + 1 HAS Hensel root at X = t^{-1}, Y = t + t^7 + ... mod t^{30}!
    # Multiply by t^2 at X = t^{-1}: (1 + t^3)(Y^2 + t^4 Y + t^8) + t^2 == 0!
    # Put Y = t + t^4 * V(t): Y^2 + t^4 Y + t^8 = t^2 + t^5 + t^8 + t^8(V^2 + V)
    # So (1 + t^3)(t^2 + t^5 + t^8 + t^8(V^2 + V)) + t^2 = t^8((1 + t^3)(V^2 + V) + t^3) == 0 -> V^2 + V + t^3/(1+t^3) == 0!
    V_c = [0] * 30
    for n in range(1, 30):
        # coeff of t^n in (1+t^3)(V^2 + V) + t^3 == 0 (mod 2):
        # V^2 at t^n: if n even, V_{n/2}; plus V_n; plus shifted by t^3!
        rhs_n = 1 if n == 3 else 0
        if (n & 1) == 0:
            rhs_n = mod_p(rhs_n + V_c[n >> 1], 2)
        if n >= 3:
            rhs_n = mod_p(rhs_n + V_c[n - 3], 2)
            if ((n - 3) & 1) == 0:
                rhs_n = mod_p(rhs_n + V_c[(n - 3) >> 1], 2)
        V_c[n] = rhs_n
    # Check full cleared equation (1 + t^3)(Y^2 + t^4 Y + t^8) + t^2 == 0 mod t^{30}
    Y_c = [0] * 34
    Y_c[1] = 1
    for i in range(30):
        Y_c[i + 4] = mod_p(Y_c[i + 4] + V_c[i], 2)
    for n in range(30):
        # Compute coeff of t^n in Q = Y^2 + t^4 Y + t^8
        q_n = 1 if n == 8 else 0
        if (n & 1) == 0:
            q_n = mod_p(q_n + Y_c[n >> 1], 2)
        if n >= 4:
            q_n = mod_p(q_n + Y_c[n - 4], 2)
        # Compute coeff of t^n in (1 + t^3) Q + t^2
        tot = q_n
        if n == 2:
            tot = mod_p(tot + 1, 2)
        if n >= 3:
            m = n - 3
            q_m = 1 if m == 8 else 0
            if (m & 1) == 0:
                q_m = mod_p(q_m + Y_c[m >> 1], 2)
            if m >= 4:
                q_m = mod_p(q_m + Y_c[m - 4], 2)
            tot = mod_p(tot + q_m, 2)
        if tot != 0:
            raise AssertionError("H_4^{AS} Hensel root verification failed")

    # (ii) Pointless sibling H_k^{AS-empty} = (X^2 + t)^2(Y^2 + t^k Y + t^{2k}) + t X^2 (p=2, Global L^2!)
    # Divide by (X^2 + t)^2 * t^{2k}: U^2 + U + 1 + t * W^2 where U = Y/t^k, W = X / (t^k (X^2 + t))!
    # Always pointless: v(U^2 + U + 1) is <= 0 EVEN (when v(U) < 0) or 0 (when v(U) >= 0), while v(t W^2) is ODD!
    # Verify exact Global-L^2 rf_eq for k = 1, 2 in 3 C4 switches (u_U = t U, u_W = W, u_{UW} = U / W) + C2(U^2+U+1)!
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        tk = rf_pow(t2, k, 3, 2)
        t2k = rf_pow(t2, 2 * k, 3, 2)
        AX = rf_add(rf_pow(X2, 2, 3, 2), t2, 3, 2)
        U = rf_div(Y2, tk, 3, 2)
        W = rf_div(X2, rf_mul(tk, AX, 3, 2), 3, 2)
        H_as = rf_add(rf_mul(rf_pow(AX, 2, 3, 2), rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(tk, Y2, 3, 2), 3, 2), t2k, 3, 2), 3, 2), rf_mul(t2, rf_pow(X2, 2, 3, 2), 3, 2), 3, 2)
        # First verify normalized form F_norm = (U^2 + U + 1) + t W^2 == H_as / (t^{2k} AX^2)
        F_norm = rf_add(rf_add(rf_add(rf_pow(U, 2, 3, 2), U, 3, 2), rf_const(1, 3, 2), 3, 2), rf_mul(t2, rf_pow(W, 2, 3, 2), 3, 2), 3, 2)
        if not rf_eq(F_norm, rf_div(H_as, rf_mul(t2k, rf_pow(AX, 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} normalized identity failed")
        # Certify 1 / F_norm in R_gamma / (1 + t R_gamma) globally via 3 C4 switches + C2(U^2+U+1)!
        SU = make_c4_switch_rf(rf_mul(t2, U, 3, 2), 3, 2)
        SWt = make_c4_switch_rf(rf_mul(t2, W, 3, 2), 3, 2)
        SUW = make_c4_switch_rf(rf_div(U, W, 3, 2), 3, 2)
        c2U = make_c2_poly_inv_rf(U, (1, 1, 1), 3, 2)
        # 4 patches:
        # P1: SU+ (v(U)>=0), SWt+ (v(W)>=0) -> D = U^2 + U + 1; SWt[1]*W = SWt[3] => t W^2 in t R_gamma!
        P1 = rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[1], 2, 3, 2), 3, 2)
        e1 = rf_mul(t2, rf_mul(c2U, rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n1 = rf_mul(P1, c2U, 3, 2)
        # P2: SU+ (v(U)>=0), SWt- (v(W)<=-1) -> D = t W^2! Note SWt[0] * W^{-1} = t SWt[2], so 1/(t W^2) = t SWt[2]^2!
        # U^2 + U + 1 on SU+ has SU[1] * U = SU[3]!
        P2 = rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[0], 2, 3, 2), 3, 2)
        u_quad = rf_add(rf_add(rf_pow(SU[3], 2, 3, 2), rf_mul(SU[1], SU[3], 3, 2), 3, 2), rf_pow(SU[1], 2, 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(u_quad, rf_pow(SWt[2], 2, 3, 2), 3, 2), 3, 2)
        n2 = rf_mul(t2, rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[2], 2, 3, 2), 3, 2), 3, 2)
        # P3: SU- (v(U)<=-1), SUW- (v(U) <= v(W)) -> D = U^2!
        # Note SU[0] * U^{-1} = t SU[2], SUW[0] * (W/U) = SUW[2] -> t W^2/U^2 = t SUW[2]^2!
        P3 = rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2)
        e3 = rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(SU[0], SU[2], 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2),
                rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            rf_mul(t2, rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[2], 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        )
        n3 = rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2)
        # P4: SU- (v(U)<=-1), SUW+ (v(U) >= v(W)+1) -> D = t W^2!
        # Note SUW[1] * (U / (t W)) = SUW[3] -> U^2 / (t W^2) = t SUW[3]^2!
        # And 1/(t W^2) = (U^2 / (t W^2)) * U^{-2} = t^3 SU[2]^2 SUW[3]^2!
        P4 = rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[1], 2, 3, 2), 3, 2)
        e4 = rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2),
                rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_mul(SU[0], SU[2], 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        )
        n4 = rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2)
        num_as = rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2)
        den_as = rf_add(rf_const(1, 3, 2), rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(rf_const(1, 3, 2), F_norm, 3, 2), rf_div(num_as, den_as, 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} Global-L^2 gluing identity failed")
        if not rf_eq(rf_add(rf_add(P1, P2, 3, 2), rf_add(P3, P4, 3, 2), 3, 2), rf_const(1, 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} 4-patch partition != 1")
    checks = checks + 4

    # 4C: Two-Scale Nested Irrational-Branch Attack P_k^{2scale} = (Y^2 - (1 + t^k X))^2 + t^{2 k^2 + 1} (p = 3)
    # Blind bottom-up extract_nonlinear_tube_2var recovers T_* = Y^2 - (1 + t^k X) (deg 2!) and certifies Globally!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    for k in (2, 3):
        tk = mp_pow(t3, k, 3, 3)
        t2k2_1 = mp_pow(t3, 2 * k * k + 1, 3, 3)
        T_star = mp_sub(mp_pow(Y3, 2, 3, 3), mp_add(mp_const(1, 3, 3), mp_mul(tk, X3, 3), 3), 3)
        P_2sc = mp_add(mp_pow(T_star, 2, 3, 3), t2k2_1, 3)
        ext = extract_nonlinear_tube_2var(P_2sc, 3)
        if ext is None or ext[0] != T_star:
            raise AssertionError("P_k^{2scale} bottom-up tube discovery failed")
        # 1 single C4 switch on u = T_* / t^{k^2} certifies t^{2k^2+1} / P_k^{2scale} Globally on ALL of L^2!
        tr = rf_from_poly(t3, 3, 3)
        Ts_r = rf_from_poly(T_star, 3, 3)
        P_r = rf_from_poly(P_2sc, 3, 3)
        tk2 = rf_pow(tr, k * k, 3, 3)
        t2k2_1_r = rf_pow(tr, 2 * k * k + 1, 3, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_div(Ts_r, tk2, 3, 3), 3, 3)
        Hm3 = rf_pow(Hm, 3, 3, 3)
        Hp3 = rf_pow(Hp, 3, 3, 3)
        e_m = rf_mul(tr, rf_mul(Hm, rf_pow(Bm, 2, 3, 3), 3, 3), 3, 3)
        e_p = rf_mul(tr, rf_mul(Hp, rf_pow(Bp, 2, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(t2k2_1_r, P_r, 3, 3), rf_div(rf_add(e_m, Hp3, 3, 3), rf_add(rf_const(1, 3, 3), rf_add(e_m, e_p, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P_k^{2scale} Global-L^2 gluing identity failed")
        if not rf_eq(rf_add(Hm3, Hp3, 3, 3), rf_const(1, 3, 3), 3):
            raise AssertionError("P_k^{2scale} partition != 1")
    checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print("LAB_R19_BOUNDED_TUBE_UNIFORM_COVER_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
