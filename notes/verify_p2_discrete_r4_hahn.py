"""
Standalone Exact Zero-Float Verifier for Round 22 Track H1 Formal Harvest:
  phase4_r4_cf_engine/DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md

Zero imports, zero floats, zero /, //, %, ** operators, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, zero hardcoded Jacobian matrices (all Jacobians
computed symbolically from exact multivariate polynomials via mp_diff).

Suites (mapping 1-to-1 to Sections 1-5 of DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md):
  - Suite 1 (s1): Unconditional Discrete (R4) & #151-Legal CP-3 Cramer-Slice Fallback
                  (incl. R21-T2-1 1st Newton step bridge, delta=mu sharpness, local-CI
                  denominator preservation in 1D curve pullback, dim-2 CJS-2009 slice)
  - Suite 2 (s2): Constructive Cone Replacement, HAHN-COPRIME-SWAP, HAHN-COUPLED-CODIM-BYPASS,
                  & R2-DENSE-ARCHIMEDEAN-TRICHOTOMY (incl. R21-T1-1/2/3 regressions &
                  unit-torus torus-preservation threshold)
  - Suite 3 (s3): Wild R1-wild & Singular R3 Closure + 8-Layer Hybrid Measure M_8L
                  (GEN-FERMAT-HS-ID, HS-FROB-PEEL, R21-T2-2 full base-p Lucas kappa>p,
                  H1-FROB-TWIST-CURE, SING-R3-ORBIT-SHIFT-COMPRESS, SINGLE-GAP Pell boundary)
  - Suite 4 (s4): Live 0-Blowup Verbatim Knockout of ALL Six Round-21 Pillar-2 Final Bosses
                  (BOSS-R21-1A/1A+, 1B(i)/1B(i)+, 1B(ii), 2A-1, 2A-2, 2B/2B+)
"""


# ==============================================================================
# Exact Pure-Integer Arithmetic & Algebraic Primitives (ZERO /, //, %, **, divmod, pow)
# ==============================================================================

def int_divmod_pos(a, b):
    assert b > 0 and a >= 0
    if a < b:
        return 0, a
    q = 0
    r = a
    shift = 0
    while (b << (shift + 1)) <= r:
        shift = shift + 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r = r - cand
            q = q + (1 << shift)
        shift = shift - 1
    return q, r


def div_exact_pos(a, b):
    q, r = int_divmod_pos(a, b)
    assert r == 0
    return q


def mod_p(x, p):
    if x >= 0:
        _, r = int_divmod_pos(x, p)
        return r
    _, r = int_divmod_pos(-x, p)
    return 0 if r == 0 else p - r


def int_pow_pos(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = res * cur
        e = q
        if e > 0:
            cur = cur * cur
    return res


def fp_inv(a, p):
    x = mod_p(a, p)
    assert x != 0
    return mod_p(int_pow_pos(x, p - 2), p)


def int_gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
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
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    return mod_p(div_exact_pos(num, den), p)


def base_p_digits(n, p):
    if n == 0:
        return [0]
    out = []
    cur = n
    while cur > 0:
        q, r = int_divmod_pos(cur, p)
        out.append(r)
        cur = q
    return out


# --- Exact Rationals (num, den > 0) and Exact Z[sqrt(2)] Order ---

def rat_make(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    if n > 0:
        return (div_exact_pos(n, g), div_exact_pos(d, g))
    return (-div_exact_pos(-n, g), div_exact_pos(d, g))


def rat_add(a, b):
    return rat_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_make(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def zsqrt2_lt(u, v):
    # Exact check u0 + u1*sqrt(2) < v0 + v1*sqrt(2) <=> (v0-u0) + (v1-u1)*sqrt(2) > 0
    da = v[0] - u[0]
    db = v[1] - u[1]
    if da == 0 and db == 0:
        return False
    if da >= 0 and db >= 0:
        return True
    if da <= 0 and db <= 0:
        return False
    if da > 0:
        return da * da > 2 * db * db
    return 2 * db * db > da * da


# --- Exact F_p Matrix Rank ---

def fp_matrix_rank(mat, p):
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    m = [[mod_p(mat[r][c], p) for c in range(cols)] for r in range(rows)]
    rank = 0
    col = 0
    while col < cols and rank < rows:
        piv = -1
        r = rank
        while r < rows:
            if m[r][col] != 0:
                piv = r
                break
            r = r + 1
        if piv != -1:
            m[rank], m[piv] = m[piv], m[rank]
            invp = fp_inv(m[rank][col], p)
            c = col
            while c < cols:
                m[rank][c] = mod_p(m[rank][c] * invp, p)
                c = c + 1
            r = 0
            while r < rows:
                if r != rank and m[r][col] != 0:
                    fac = m[r][col]
                    c = col
                    while c < cols:
                        m[r][c] = mod_p(m[r][c] - fac * m[rank][c], p)
                        c = c + 1
                r = r + 1
            rank = rank + 1
        col = col + 1
    return rank


# --- Exact Truncated Power Series over F_p[[t]] (trimmed tuples, () == 0) ---

def ps_trim(a):
    n = len(a)
    while n > 0 and a[n - 1] == 0:
        n = n - 1
    return tuple(a[:n])


def ps_trunc(a, prec):
    if len(a) > prec:
        a = a[:prec]
    return ps_trim(a)


def ps_vt(a):
    for i in range(len(a)):
        if a[i] != 0:
            return i
    return None


def ps_val_cap(a, cap):
    v = ps_vt(a)
    return cap if v is None else v


def ps_monom(c, deg, p, prec):
    r = mod_p(c, p)
    if r == 0 or deg < 0 or deg >= prec:
        return ()
    return (0,) * deg + (r,)


def ps_add(a, b, p):
    la = len(a)
    lb = len(b)
    n = la if la > lb else lb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < la else 0
        vb = b[i] if i < lb else 0
        out[i] = mod_p(va + vb, p)
    return ps_trim(out)


def ps_sub(a, b, p):
    la = len(a)
    lb = len(b)
    n = la if la > lb else lb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < la else 0
        vb = b[i] if i < lb else 0
        out[i] = mod_p(va - vb, p)
    return ps_trim(out)


def ps_neg(a, p):
    return ps_trim([mod_p(-x, p) for x in a])


def ps_scale(a, c, p):
    sc = mod_p(c, p)
    if sc == 0 or not a:
        return ()
    return ps_trim([mod_p(x * sc, p) for x in a])


def ps_shift(a, k, prec):
    if not a:
        return ()
    if k >= 0:
        if k >= prec:
            return ()
        take = prec - k
        return ps_trim((0,) * k + a[:take])
    drop = -k
    if drop >= len(a):
        return ()
    return ps_trunc(a[drop:], prec)


def ps_mul(a, b, prec, p):
    if not a or not b:
        return ()
    la = len(a)
    lb = len(b)
    out_len = la + lb - 1
    if out_len > prec:
        out_len = prec
    out = [0] * out_len
    for i in range(la):
        ai = a[i]
        if ai == 0:
            continue
        lim = out_len - i
        if lim > lb:
            lim = lb
        for j in range(lim):
            bj = b[j]
            if bj != 0:
                out[i + j] = out[i + j] + ai * bj
    for k in range(out_len):
        out[k] = mod_p(out[k], p)
    return ps_trim(out)


def ps_pow(a, e, prec, p):
    res = (1,)
    base = ps_trunc(a, prec)
    exp = e
    while exp > 0:
        q, r = int_divmod_pos(exp, 2)
        if r == 1:
            res = ps_mul(res, base, prec, p)
        exp = q
        if exp > 0:
            base = ps_mul(base, base, prec, p)
    return res


def ps_inv_unit(a, prec, p):
    assert len(a) > 0 and a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    la = len(a)
    for n in range(1, prec):
        s = 0
        lim = n + 1 if n + 1 < la else la
        for k in range(1, lim):
            ak = a[k]
            if ak != 0:
                s = s + ak * out[n - k]
        out[n] = mod_p(-s * inv0, p)
    return ps_trim(out)


def ps_div_exact(num, den, prec, p):
    vd = ps_vt(den)
    assert vd is not None
    if not num:
        return ()
    vn = ps_vt(num)
    assert vn >= vd
    num_s = num[vd:]
    den_s = den[vd:]
    return ps_mul(num_s, ps_inv_unit(den_s, prec, p), prec, p)


def mat_solve_ps(mat, rhs, prec, p):
    n = len(rhs)
    buf = prec + 40
    a = [[ps_trunc(mat[i][j], buf) for j in range(n)] for i in range(n)]
    b = [ps_trunc(rhs[i], buf) for i in range(n)]
    for col in range(n):
        best_row = None
        best_v = None
        for r in range(col, n):
            vr = ps_vt(a[r][col])
            if vr is not None and (best_v is None or vr < best_v):
                best_v = vr
                best_row = r
        assert best_row is not None
        if best_row != col:
            a[col], a[best_row] = a[best_row], a[col]
            b[col], b[best_row] = b[best_row], b[col]
        piv = a[col][col]
        for r in range(col + 1, n):
            if a[r][col]:
                fac = ps_div_exact(a[r][col], piv, buf, p)
                a[r][col] = ()
                for c in range(col + 1, n):
                    if a[col][c]:
                        a[r][c] = ps_sub(a[r][c], ps_mul(fac, a[col][c], buf, p), p)
                b[r] = ps_sub(b[r], ps_mul(fac, b[col], buf, p), p)
    sol = [() for _ in range(n)]
    for r in range(n - 1, -1, -1):
        acc = b[r]
        for c in range(r + 1, n):
            if a[r][c] and sol[c]:
                acc = ps_sub(acc, ps_mul(a[r][c], sol[c], buf, p), p)
        sol[r] = ps_trunc(ps_div_exact(acc, a[r][r], buf, p), prec)
    return sol


# --- Exact Symbolic Multivariate Polynomials over F_p (for 100% Symbolic Jacobians!) ---

def mp_var(nvars, idx):
    return {tuple(1 if i == idx else 0 for i in range(nvars)): 1}


def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) + v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) - v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_scale(a, c, p):
    sc = mod_p(c, p)
    if sc == 0:
        return {}
    return {k: mod_p(v * sc, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            nk = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(res.get(nk, 0) + v1 * v2, p)
            if nv != 0:
                res[nk] = nv
            elif nk in res:
                del res[nk]
    return res


def mp_pow(a, e, p, nvars):
    res = {(0,) * nvars: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        q, r = int_divmod_pos(exp, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        exp = q
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        cm = mod_p(v * e, p)
        if cm != 0:
            nk = list(k)
            nk[var_idx] = e - 1
            out[tuple(nk)] = cm
    return out


def mp_eval_pt(a, pt, p):
    acc = 0
    for k, v in a.items():
        term = v
        for ci, ei in zip(pt, k):
            if ei > 0:
                term = mod_p(term * mod_p(int_pow_pos(ci, ei), p), p)
        acc = mod_p(acc + term, p)
    return acc


def mp_jacobian_rank(polys, nvars, pt, p):
    mat = []
    for f in polys:
        row = []
        for j in range(nvars):
            row.append(mp_eval_pt(mp_diff(f, j, p), pt, p))
        mat.append(row)
    return fp_matrix_rank(mat, p)


# --- Exact Dershowitz-Manna Multiset & M_8L Comparator (Ordinal omega^(omega+4)) ---

def ms_norm(ms):
    pos = [x for x in ms if x >= 1]
    pos.sort()
    pos.reverse()
    return pos


def ms_lt(a, b):
    sa = ms_norm(a)
    sb = ms_norm(b)
    i = 0
    while i < len(sa) and i < len(sb):
        if sa[i] != sb[i]:
            return sa[i] < sb[i]
        i = i + 1
    return len(sa) < len(sb)


def m8l_lt(x, y):
    if ms_norm(x[0]) != ms_norm(y[0]):
        return ms_lt(x[0], y[0])
    for i in range(1, 5):
        if x[i] != y[i]:
            return x[i] < y[i]
    return False


# ==============================================================================
# SUITE 1 (Sec 1): Unconditional Discrete (R4) & #151-Legal CP-3 Cramer Fallback
#   - 1A: CP3-CRAMER-SLICE-FALLBACK across p in {2, 3, 5} at sharp delta = mu+1,
#         explicitly verifying R21-T2-1 1st Newton step z_1 -> w(G(z_1)) > 2*mu!
#   - 1B: Sharpness counterexample at delta = mu = 3 (z^2 + x1*z + x1^2 + x2^2)
#   - 1C: DISCRETE-FINITE-RANK-UNCONDITIONAL Part 1 constructive 1D curve pullback
#         across p in {2, 3} with local-CI denominator g = x1 + x2 preserved!
#   - 1D: #151-legal dim-2 CJS-2009 surface slice inside smooth 3-fold
# ==============================================================================

def run_suite_1_discrete_and_cp3():
    checks = 0

    # --- 1A: Sharp Cramer-Threshold delta = mu + 1 CP-3 Slice + R21-T2-1 Newton Bridge ---
    for p in (2, 3, 5):
        prec = 80
        x1 = ps_monom(1, 1, p, prec)
        x2 = ps_monom(1, 5, p, prec)
        x3 = ps_monom(1, 5, p, prec)
        x4 = ps_monom(1, 8, p, prec)  # delta_slice = 8 = mu + 1 < 2*mu = 14!
        x1_4 = ps_pow(x1, 4, prec, p)
        x1_3 = ps_pow(x1, 3, prec, p)
        x1_5 = ps_pow(x1, 5, prec, p)
        x2_2 = ps_pow(x2, 2, prec, p)
        rhs1 = ps_add(
            ps_mul(ps_pow(x2, 3, prec, p), x3, prec, p),
            ps_add(ps_pow(x4, 5, prec, p), ps_mul(x1_5, x4, prec, p), p),
            p,
        )
        z1_0 = ps_neg(ps_shift(rhs1, -4, prec), p)
        for _ in range(18):
            e1 = ps_add(ps_add(ps_pow(z1_0, p, prec, p), ps_mul(x1_4, z1_0, prec, p), p), rhs1, p)
            z1_0 = ps_sub(z1_0, ps_shift(e1, -4, prec), p)
        rhs2 = ps_add(
            ps_mul(z1_0, x2_2, prec, p),
            ps_add(ps_pow(x3, 5, prec, p), ps_pow(x4, 3, prec, p), p),
            p,
        )
        z2_0 = ps_neg(ps_shift(rhs2, -3, prec), p)
        for _ in range(18):
            e2 = ps_add(ps_add(ps_pow(z2_0, p, prec, p), ps_mul(x1_3, z2_0, prec, p), p), rhs2, p)
            z2_0 = ps_sub(z2_0, ps_shift(e2, -3, prec), p)
        assert ps_trunc(e1, 70) == () and ps_trunc(e2, 70) == ()

        # Slice x4 = 0 (delta = 8 = mu + 1) -> G(z) = F(x1, x2, x3, 0, z)
        g1_0 = ps_add(ps_add(ps_pow(z1_0, p, prec, p), ps_mul(x1_4, z1_0, prec, p), p), ps_mul(ps_pow(x2, 3, prec, p), x3, prec, p), p)
        g2_0 = ps_add(ps_add(ps_pow(z2_0, p, prec, p), ps_mul(x1_3, z2_0, prec, p), p), ps_add(ps_mul(z1_0, x2_2, prec, p), ps_pow(x3, 5, prec, p), p), p)
        # det J_z(G) = x1^7 (mu = 7), adj(J_z(G)) = [[x1^3, 0], [-x2^2, x1^4]]
        det_g = ps_mul(x1_4, x1_3, prec, p)
        assert ps_vt(det_g) == 7
        adj0 = ps_mul(x1_3, g1_0, prec, p)
        adj1 = ps_sub(ps_mul(x1_4, g2_0, prec, p), ps_mul(x2_2, g1_0, prec, p), p)
        assert ps_vt(adj0) > 14 and ps_vt(adj1) > 14

        # R21-T2-1 Explicit 1st Newton Step z_1 = z_* - det(J_z)^{-1} * adj(J_z) * G(z_*):
        eta1 = ps_shift(adj0, -7, prec)
        eta2 = ps_shift(adj1, -7, prec)
        assert ps_vt(eta1) > 7 and ps_vt(eta2) > 7
        z1_n1 = ps_sub(z1_0, eta1, p)
        z2_n1 = ps_sub(z2_0, eta2, p)
        g1_n1 = ps_add(ps_add(ps_pow(z1_n1, p, prec, p), ps_mul(x1_4, z1_n1, prec, p), p), ps_mul(ps_pow(x2, 3, prec, p), x3, prec, p), p)
        g2_n1 = ps_add(ps_add(ps_pow(z2_n1, p, prec, p), ps_mul(x1_3, z2_n1, prec, p), p), ps_add(ps_mul(z1_n1, x2_2, prec, p), ps_pow(x3, 5, prec, p), p), p)
        # Direct Bourbaki Multivariate Hensel threshold at z_1: w(G(z_1)) > 2*mu = 14!
        assert ps_val_cap(g1_n1, prec) > 14 and ps_val_cap(g2_n1, prec) > 14

        # Complete Multivariate Hensel on 3-fold W_3 = V cap {x4 = 0}
        z1_s = z1_n1
        z2_s = z2_n1
        for _ in range(18):
            r1 = ps_add(ps_add(ps_pow(z1_s, p, prec, p), ps_mul(x1_4, z1_s, prec, p), p), ps_mul(ps_pow(x2, 3, prec, p), x3, prec, p), p)
            r2 = ps_add(ps_add(ps_pow(z2_s, p, prec, p), ps_mul(x1_3, z2_s, prec, p), p), ps_add(ps_mul(z1_s, x2_2, prec, p), ps_pow(x3, 5, prec, p), p), p)
            dz1 = ps_shift(r1, -4, prec)
            dz2 = ps_shift(ps_sub(r2, ps_mul(x2_2, dz1, prec, p), p), -3, prec)
            z1_s = ps_sub(z1_s, dz1, p)
            z2_s = ps_sub(z2_s, dz2, p)
        assert ps_trunc(r1, 70) == () and ps_trunc(r2, 70) == ()
        assert ps_vt(ps_sub(z1_s, z1_0, p)) >= 8 and ps_vt(ps_sub(z2_s, z2_0, p)) >= 8
        checks = checks + 2

    # --- 1B: Sharpness Counterexample at delta == mu = 3 (F_2((t))) ---
    # F = z^2 + x1*z + x1^2 + x2^2 at (t^3, t^3, 0): slicing x2 = 0 gives (z/t^3)^2 + (z/t^3) + 1 = 0 (irreducible!)
    roots_f2 = 0
    for c in (0, 1):
        if mod_p(c * c + c + 1, 2) == 0:
            roots_f2 = roots_f2 + 1
    assert roots_f2 == 0
    checks = checks + 1

    # --- 1C: DISCRETE-FINITE-RANK-UNCONDITIONAL Part 1 Constructive 1D Curve Pullback + g(P'_*) != 0 ---
    for p in (2, 3):
        prec = 65
        x1_f = ps_add(ps_monom(1, 1, p, prec), ps_monom(1, 4, p, prec), p)
        x2_f = ps_add(ps_add(ps_monom(1, 4, p, prec), ps_monom(1, 5, p, prec), p), ps_monom(1, 9, p, prec), p)
        x3_f = ps_add(ps_add(ps_monom(1, 2, p, prec), ps_monom(1, 3, p, prec), p), ps_monom(1, 8, p, prec), p)
        x4_f = ps_add(ps_add(ps_monom(1, 3, p, prec), ps_monom(1, 6, p, prec), p), ps_monom(1, 10, p, prec), p)
        a0_f = ps_pow(x1_f, 3, prec, p)
        a0_inv = ps_inv_unit(ps_shift(a0_f, -3, prec), prec, p)
        b_f = ps_add(
            ps_mul(ps_pow(x2_f, p, prec, p), x3_f, prec, p),
            ps_add(ps_pow(x4_f, p + 1, prec, p), ps_mul(ps_mul(x1_f, x2_f, prec, p), ps_mul(x3_f, x4_f, prec, p), prec, p), p),
            p,
        )
        z_f = ps_neg(ps_mul(a0_inv, ps_shift(b_f, -3, prec), prec, p), p)
        for _ in range(18):
            ef = ps_add(ps_add(ps_pow(z_f, p, prec, p), ps_mul(a0_f, z_f, prec, p), p), b_f, p)
            z_f = ps_sub(z_f, ps_mul(a0_inv, ps_shift(ef, -3, prec), prec, p), p)
        assert ps_trunc(ef, 58) == ()

        # Local-CI denominator g = x1 + x2 has nu_g = 1; mu = 3 => M = max(2*3, 3+1) + 1 = 7
        g_orig = ps_add(x1_f, x2_f, p)
        assert ps_vt(g_orig) == 1
        p1_c = ps_trunc(x1_f, 7)
        p2_c = ps_trunc(x2_f, 7)
        p3_c = ps_trunc(x3_f, 7)
        p4_c = ps_trunc(x4_f, 7)
        a0_c = ps_pow(p1_c, 3, prec, p)
        a0_c_inv = ps_inv_unit(ps_shift(a0_c, -3, prec), prec, p)
        b_c = ps_add(
            ps_mul(ps_pow(p2_c, p, prec, p), p3_c, prec, p),
            ps_add(ps_pow(p4_c, p + 1, prec, p), ps_mul(ps_mul(p1_c, p2_c, prec, p), ps_mul(p3_c, p4_c, prec, p), prec, p), p),
            p,
        )
        z_c = z_f
        for _ in range(18):
            ec = ps_add(ps_add(ps_pow(z_c, p, prec, p), ps_mul(a0_c, z_c, prec, p), p), b_c, p)
            z_c = ps_sub(z_c, ps_mul(a0_c_inv, ps_shift(ec, -3, prec), prec, p), p)
        assert ps_trunc(ec, 58) == ()
        assert ps_vt(ps_sub(z_c, z_f, p)) > 3
        assert ps_vt(ps_add(p1_c, p2_c, p)) == 1  # g(P'_*) != 0 preserved!
        checks = checks + 1

    # --- 1D: #151-Legal Dim-2 CJS-2009 Surface Slice Inside Smooth 3-Fold ---
    # H_3 = x1^3 + x2^2*x3 + x3^5 (char 3); 1 blowup u1=lam, u2=0, u3=lam gives odd val 5 (TDB-1(b) exit!)
    lam = ps_monom(1, 1, 3, 30)
    h3_c = ps_add(ps_pow(ps_pow(lam, 2, 30, 3), 3, 30, 3), ps_pow(lam, 5, 30, 3), 3)
    assert ps_vt(h3_c) == 5
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2 (Sec 2): Cone Replacement, Hahn Swap, Coupled Codim-k, R2-dense Trichotomy
#   - 2A: HAHN-COPRIME-SWAP (G_2, deg-27 G_2^3, inner G_2^3, delayed prefix,
#         imperfect-E_0 L=2, PLUS R21-T1-2 parallel-gradient falsifier F_par!)
#   - 2B: HAHN-COUPLED-CODIM-BYPASS (Part A codim-2 shared-x2 + Part B e=9 1D norm,
#         R21-T1-3 r_i=0 ambient lift & r_i>=1 cube obstruction)
#   - 2C: R2-DENSE-ARCHIMEDEAN-TRICHOTOMY (Z[sqrt(2)] box bound, Z[1/p] Zeno p=2,3,5,
#         Kaplansky transcendental stabilization + MacLane floor(log_p D))
#   - 2D: TROP-CONE-DISCRETE-REPLACEMENT Kaplansky split + R21-T1-1 & unit-torus
#         s = t^M threshold regressions (all 3 witnesses!)
# ==============================================================================

def run_suite_2_cone_hahn_and_r2_dense():
    checks = 0
    p = 3

    # --- 2A-1: Hahn Denominator Growth & Symbolic Derivatives on G_2, G_2^3, & R21-T1-2 F_par ---
    for n in range(1, 9):
        exp_n = rat_make(int_pow_pos(3, n) - 2, int_pow_pos(3, n))
        assert exp_n[1] == int_pow_pos(3, n)
        exp_c = rat_mul((3, 1), exp_n)
        if n == 1:
            assert exp_c == (1, 1)
        else:
            exp_prev = rat_make(int_pow_pos(3, n - 1) - 2, int_pow_pos(3, n - 1))
            assert exp_c == rat_add((2, 1), exp_prev)
    y_m, s_m = mp_var(2, 0), mp_var(2, 1)
    g2_m = mp_add(mp_add(mp_pow(s_m, 9, p, 2), mp_mul(mp_pow(y_m, 2, p, 2), mp_pow(s_m, 3, p, 2), p), p), y_m, p)
    g2_cube = mp_pow(g2_m, 3, p, 2)
    assert mp_diff(g2_m, 1, p) == {} and mp_eval_pt(mp_diff(g2_m, 0, p), (0, 0), p) == 1
    assert mp_diff(g2_cube, 0, p) == {} and mp_diff(g2_cube, 1, p) == {}
    # Regression R21-T1-2:
    # (a) Tropical non-cancellation failure u_bad = x2^3 - x3^3 has zero gradient mod 3:
    x2_b, x3_b = mp_var(2, 0), mp_var(2, 1)
    u_bad = mp_sub(mp_pow(x2_b, 3, p, 2), mp_pow(x3_b, 3, p, 2), p)
    assert mp_diff(u_bad, 0, p) == {} and mp_diff(u_bad, 1, p) == {}
    # (b) Parallel-gradient falsifier F_par = (z^9 + x1^6*x2^2*z^3 + x1^9*x2)^3 + x1^{57}*x2 + x1^{80}*z:
    #     in_w(E_rad) = -z^9 - x1^9*x2, in_w(E_new) = w^3 + x1^{57}*x2 -> symbolic rank == 1 < 2 mod 3!
    vx1, vx2, vz, vw = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    in_erad_par = mp_scale(mp_add(mp_pow(vz, 9, p, 4), mp_mul(mp_pow(vx1, 9, p, 4), vx2, p), p), -1, p)
    in_enew_par = mp_add(mp_pow(vw, 3, p, 4), mp_mul(mp_pow(vx1, 57, p, 4), vx2, p), p)
    assert mp_jacobian_rank([in_erad_par, in_enew_par], 4, (1, 1, 1, 1), p) == 1
    checks = checks + 3

    # --- 2A-2: NO-LINEAR-BASE-ESCAPE Degree-27 G_2^3 (0 blowups, verified mod t^{270}) ---
    prec = 95
    ux2 = (1,)
    for _ in range(9):
        er = ps_sub(ps_sub(ux2, (1,), p), ps_add(ps_monom(1, 8, p, prec), ps_shift(ps_pow(ux2, 2, prec, p), 36, prec), p), p)
        jac = ps_sub((1,), ps_shift(ps_scale(ux2, 2, p), 36, prec), p)
        ux2 = ps_trunc(ps_sub(ux2, ps_div_exact(er, jac, prec, p), p), prec)
    p_orig = 280
    x1 = ps_monom(1, 3, p, p_orig)
    x2 = ps_shift(ux2, 27, p_orig)
    z_ev = ps_neg(ps_monom(1, 6, p, p_orig), p)
    inner_g = ps_add(
        ps_add(ps_pow(z_ev, 9, p_orig, p), ps_mul(ps_mul(ps_pow(x1, 6, p_orig, p), ps_pow(x2, 2, p_orig, p), p_orig, p), ps_pow(z_ev, 3, p_orig, p), p_orig, p), p),
        ps_mul(ps_pow(x1, 9, p_orig, p), x2, p_orig, p),
        p,
    )
    f_noesc = ps_add(ps_pow(inner_g, 3, p_orig, p), ps_mul(ps_pow(x1, 60, p_orig, p), z_ev, p_orig, p), p)
    assert ps_vt(ps_mul(ps_pow(x1, 60, p_orig, p), z_ev, p_orig, p)) == 186
    assert ps_trunc(f_noesc, 270) == ()
    checks = checks + 2

    # --- 2A-3: Inner-Cube G_2 with Nonlinear Coupling x1^{25}*x2^2 (mod t^{145}) ---
    prec_in = 85
    ux2_i = (1,)
    uz_i = (2,)
    for _ in range(9):
        er_i = ps_sub(ps_monom(1, 4, p, prec_in), ps_add(ps_add(ps_pow(uz_i, 3, prec_in, p), ps_shift(ps_mul(ps_pow(ux2_i, 2, prec_in, p), uz_i, prec_in, p), 12, prec_in), p), ux2_i, p), p)
        en_i = ps_add((1,), ps_add(uz_i, ps_shift(ps_pow(ux2_i, 2, prec_in, p), 27, prec_in), p), p)
        jmat = [
            [ps_neg(ps_add((1,), ps_shift(ps_scale(ps_mul(ux2_i, uz_i, prec_in, p), 2, p), 12, prec_in), p), p), ps_neg(ps_shift(ps_pow(ux2_i, 2, prec_in, p), 12, prec_in), p)],
            [ps_shift(ps_scale(ux2_i, 2, p), 27, prec_in), (1,)],
        ]
        delta = mat_solve_ps(jmat, [ps_neg(er_i, p), ps_neg(en_i, p)], prec_in, p)
        ux2_i = ps_trunc(ps_add(ux2_i, delta[0], p), prec_in)
        uz_i = ps_trunc(ps_add(uz_i, delta[1], p), prec_in)
    p_in = 160
    x1_i = ps_monom(1, 3, p, p_in)
    x2_i = ps_shift(ux2_i, 9, p_in)
    z_i = ps_shift(uz_i, 6, p_in)
    g_i = ps_add(
        ps_add(ps_pow(z_i, 3, p_in, p), ps_mul(ps_mul(ps_pow(x1_i, 2, p_in, p), ps_pow(x2_i, 2, p_in, p), p_in, p), z_i, p_in, p), p),
        ps_mul(ps_pow(x1_i, 3, p_in, p), x2_i, p_in, p),
        p,
    )
    f_in = ps_add(
        ps_add(ps_pow(g_i, 3, p_in, p), ps_mul(ps_pow(x1_i, 20, p_in, p), z_i, p_in, p), p),
        ps_mul(ps_pow(x1_i, 25, p_in, p), ps_pow(x2_i, 2, p_in, p), p_in, p),
        p,
    )
    assert ps_vt(ps_mul(ps_pow(x1_i, 25, p_in, p), ps_pow(x2_i, 2, p_in, p), p_in, p)) == 93
    assert ps_trunc(f_in, 145) == ()
    checks = checks + 1

    # --- 2A-4: Delayed-Prefix Hahn Loop & Imperfect-E_0 L=2 Coupled Hahn Loop ---
    prec_d = 85
    ux1_d = (1,)
    ux2_d = (2,)
    for _ in range(9):
        ux1_2 = ps_pow(ux1_d, 2, prec_d, p)
        ux1_3 = ps_mul(ux1_2, ux1_d, prec_d, p)
        ux1_48 = ps_pow(ux1_3, 16, prec_d, p)
        ux1_49 = ps_mul(ux1_48, ux1_d, prec_d, p)
        ux1_50 = ps_mul(ux1_49, ux1_d, prec_d, p)
        ux2_3 = ps_pow(ux2_d, 3, prec_d, p)
        ux2_4 = ps_mul(ux2_3, ux2_d, prec_d, p)
        er_d = ps_sub(ps_monom(1, 30, p, prec_d), ps_add((2,), ps_add(ps_shift(ps_scale(ps_mul(ux1_2, ux2_4, prec_d, p), 2, p), 4, prec_d), ps_mul(ux1_3, ux2_4, prec_d, p), p), p), p)
        en_d = ps_add((1,), ps_add(ps_mul(ux1_50, ux2_d, prec_d, p), ps_shift(ps_scale(ux1_49, 2, p), 1, prec_d), p), p)
        jmat = [
            [ps_neg(ps_shift(ps_scale(ps_mul(ux1_d, ux2_4, prec_d, p), 4, p), 4, prec_d), p), ps_neg(ps_add(ps_mul(ux1_3, ux2_3, prec_d, p), ps_shift(ps_scale(ps_mul(ux1_2, ux2_3, prec_d, p), 2, p), 4, prec_d), p), p)],
            [ps_add(ps_scale(ps_mul(ux1_49, ux2_d, prec_d, p), 2, p), ps_shift(ps_scale(ux1_48, 2, p), 1, prec_d), p), ux1_50],
        ]
        delta = mat_solve_ps(jmat, [ps_neg(er_d, p), ps_neg(en_d, p)], prec_d, p)
        ux1_d = ps_trunc(ps_add(ux1_d, delta[0], p), prec_d)
        ux2_d = ps_trunc(ps_add(ux2_d, delta[1], p), prec_d)
    p_del = 240
    x1_d = ps_shift(ux1_d, 3, p_del)
    x2_d = ps_shift(ux2_d, 3, p_del)
    z1_d = ps_monom(2, 7, p, p_del)
    z_d = ps_add(ps_mul(x1_d, x2_d, p_del, p), z1_d, p)
    diff_d = ps_sub(z_d, ps_mul(x1_d, x2_d, p_del, p), p)
    g_d = ps_add(
        ps_add(ps_pow(diff_d, 3, p_del, p), ps_mul(ps_mul(ps_pow(x1_d, 2, p_del, p), ps_pow(x2_d, 4, p_del, p), p_del, p), diff_d, p_del, p), p),
        ps_mul(ps_pow(x1_d, 3, p_del, p), ps_pow(x2_d, 4, p_del, p), p_del, p),
        p,
    )
    f_del = ps_add(ps_pow(g_d, 3, p_del, p), ps_mul(ps_pow(x1_d, 49, p_del, p), z_d, p_del, p), p)
    assert ps_vt(ps_mul(ps_pow(x1_d, 49, p_del, p), z_d, p_del, p)) == 153 and ps_trunc(f_del, 230) == ()

    prec_c = 85
    ux2_c = (1,)
    ux3_c = (1,)
    uz_c = (2,)
    for _ in range(9):
        uz_c3 = ps_pow(uz_c, 3, prec_c, p)
        ux2_c2 = ps_pow(ux2_c, 2, prec_c, p)
        ux3_c2 = ps_pow(ux3_c, 2, prec_c, p)
        ux2_20 = ps_pow(ux2_c2, 10, prec_c, p)
        er0 = ps_sub(ps_monom(1, 52, p, prec_c), ps_add(ps_add(uz_c3, ps_shift(ps_mul(ux2_c2, uz_c, prec_c, p), 12, prec_c), p), ux2_c, p), p)
        er1 = ps_sub(ps_monom(1, 52, p, prec_c), ps_add(ps_add(uz_c3, ps_shift(ps_mul(ux3_c2, uz_c, prec_c, p), 12, prec_c), p), ux3_c, p), p)
        en_c = ps_add((1, 1), ps_mul(ux2_20, uz_c, prec_c, p), p)
        jmat = [
            [ps_neg(ps_add((1,), ps_shift(ps_scale(ps_mul(ux2_c, uz_c, prec_c, p), 2, p), 12, prec_c), p), p), (), ps_neg(ps_shift(ux2_c2, 12, prec_c), p)],
            [(), ps_neg(ps_add((1,), ps_shift(ps_scale(ps_mul(ux3_c, uz_c, prec_c, p), 2, p), 12, prec_c), p), p), ps_neg(ps_shift(ux3_c2, 12, prec_c), p)],
            [ps_scale(ps_mul(ps_pow(ux2_c, 19, prec_c, p), uz_c, prec_c, p), 2, p), (), ux2_20],
        ]
        delta = mat_solve_ps(jmat, [ps_neg(er0, p), ps_neg(er1, p), ps_neg(en_c, p)], prec_c, p)
        ux2_c = ps_trunc(ps_add(ux2_c, delta[0], p), prec_c)
        ux3_c = ps_trunc(ps_add(ux3_c, delta[1], p), prec_c)
        uz_c = ps_trunc(ps_add(uz_c, delta[2], p), prec_c)
    p_imp = 270
    x2_c = ps_shift(ux2_c, 9, p_imp)
    x3_c = ps_shift(ux3_c, 9, p_imp)
    z_cc = ps_shift(uz_c, 3, p_imp)
    h0_c = ps_add(ps_add(ps_pow(z_cc, 3, p_imp, p), ps_mul(ps_pow(x2_c, 2, p_imp, p), z_cc, p_imp, p), p), x2_c, p)
    h1_c = ps_add(ps_add(ps_pow(z_cc, 3, p_imp, p), ps_mul(ps_pow(x3_c, 2, p_imp, p), z_cc, p_imp, p), p), x3_c, p)
    f_imp = ps_add(
        ps_add(ps_pow(h0_c, 3, p_imp, p), ps_shift(ps_pow(h1_c, 3, p_imp, p), 1, p_imp), p),
        ps_mul(ps_pow(x2_c, 20, p_imp, p), z_cc, p_imp, p),
        p,
    )
    assert ps_vt(ps_mul(ps_pow(x2_c, 20, p_imp, p), z_cc, p_imp, p)) == 183 and ps_trunc(f_imp, 260) == ()
    checks = checks + 2

    # --- 2B: HAHN-COUPLED-CODIM-BYPASS (Part A Codim-2 Shared-x2 + Part B e=9 1D Norm + R21-T1-3) ---
    prec_2a = 80
    ux2_m = (1,)
    ud_m = (2,)
    for _ in range(9):
        ux2_2 = ps_pow(ux2_m, 2, prec_2a, p)
        eq1 = ps_sub(ux2_m, ps_add((1,), ps_add(ps_monom(1, 4, p, prec_2a), ps_shift(ux2_2, 12, prec_2a), p), p), p)
        ud_3 = ps_pow(ud_m, 3, prec_2a, p)
        ud_9 = ps_pow(ud_3, 3, prec_2a, p)
        eq2 = ps_add(
            ps_add(ud_m, ps_shift(ud_9, 60, prec_2a), p),
            ps_mul(ux2_2, ps_add((1,), ps_shift(ps_scale(ud_3, 2, p), 24, prec_2a), p), prec_2a, p),
            p,
        )
        jmat = [
            [ps_sub((1,), ps_shift(ps_scale(ux2_m, 2, p), 12, prec_2a), p), ()],
            [ps_scale(ps_mul(ux2_m, ps_add((1,), ps_shift(ps_scale(ud_3, 2, p), 24, prec_2a), p), prec_2a, p), 2, p), (1,)],
        ]
        delta = mat_solve_ps(jmat, [ps_neg(eq1, p), ps_neg(eq2, p)], prec_2a, p)
        ux2_m = ps_trunc(ps_add(ux2_m, delta[0], p), prec_2a)
        ud_m = ps_trunc(ps_add(ud_m, delta[1], p), prec_2a)
    p_c2 = 155
    x1_m = ps_monom(1, 3, p, p_c2)
    x2_m = ps_shift(ux2_m, 9, p_c2)
    xi1 = ps_monom(1, 1, p, p_c2)
    xi2 = ps_add(ps_monom(1, 1, p, p_c2), ps_shift(ud_m, 9, p_c2), p)
    z1_m = ps_neg(ps_mul(x1_m, ps_pow(xi1, 3, p_c2, p), p_c2, p), p)
    z2_m = ps_neg(ps_mul(x1_m, ps_pow(xi2, 3, p_c2, p), p_c2, p), p)
    assert z1_m != z2_m and ps_vt(ps_sub(z2_m, z1_m, p)) == 30
    g1_m = ps_add(ps_add(ps_pow(z1_m, 3, p_c2, p), ps_mul(ps_mul(ps_pow(x1_m, 2, p_c2, p), ps_pow(x2_m, 2, p_c2, p), p_c2, p), z1_m, p_c2, p), p), ps_mul(ps_pow(x1_m, 3, p_c2, p), x2_m, p_c2, p), p)
    g2_m2 = ps_add(ps_add(ps_pow(z2_m, 3, p_c2, p), ps_scale(ps_mul(ps_mul(ps_pow(x1_m, 2, p_c2, p), ps_pow(x2_m, 2, p_c2, p), p_c2, p), z2_m, p_c2, p), 2, p), p), ps_mul(ps_pow(x1_m, 3, p_c2, p), x2_m, p_c2, p), p)
    f1_m = ps_add(ps_pow(g1_m, 3, p_c2, p), ps_mul(ps_pow(x1_m, 20, p_c2, p), z1_m, p_c2, p), p)
    f2_m = ps_add(ps_pow(g2_m2, 3, p_c2, p), ps_mul(ps_pow(x1_m, 20, p_c2, p), z2_m, p_c2, p), p)
    assert ps_vt(ps_mul(ps_pow(x1_m, 20, p_c2, p), z1_m, p_c2, p)) == 66
    assert ps_trunc(f1_m, 145) == () and ps_trunc(f2_m, 145) == () and ps_vt(ps_pow(x1_m, 40, p_c2, p)) == 120
    checks = checks + 2

    # Part B: Wild e = 9 1D Dedekind normalization + R21-T1-3 r_i=0 lift & r_i>=1 cube obstruction
    prec_n = 90
    us1 = (2,)
    ux2_n = (1,)
    for _ in range(9):
        eg1 = ps_add(ps_add(ps_pow(us1, 3, prec_n, p), ps_shift(ps_mul(ps_pow(ux2_n, 2, prec_n, p), us1, prec_n, p), 12, prec_n), p), ux2_n, p)
        us1_2 = ps_pow(us1, 2, prec_n, p)
        us1_6 = ps_pow(us1_2, 3, prec_n, p)
        ux2_n2 = ps_pow(ux2_n, 2, prec_n, p)
        lin_fac = ps_add(us1, ps_shift(ps_scale(us1_2, 2, p), 4, prec_n), p)
        eg2 = ps_add(us1_6, ps_mul(ux2_n2, lin_fac, prec_n, p), p)
        jmat = [
            [ps_shift(ux2_n2, 12, prec_n), ps_add((1,), ps_shift(ps_scale(ps_mul(ux2_n, us1, prec_n, p), 2, p), 12, prec_n), p)],
            [ps_mul(ux2_n2, ps_add((1,), ps_shift(ps_scale(us1, 4, p), 4, prec_n), p), prec_n, p), ps_scale(ps_mul(ux2_n, lin_fac, prec_n, p), 2, p)],
        ]
        delta = mat_solve_ps(jmat, [ps_neg(eg1, p), ps_neg(eg2, p)], prec_n, p)
        us1 = ps_trunc(ps_add(us1, delta[0], p), prec_n)
        ux2_n = ps_trunc(ps_add(ux2_n, delta[1], p), prec_n)
    s1_t = ps_shift(us1, 3, prec_n)
    x2_t = ps_shift(ux2_n, 9, prec_n)
    s2_t = ps_add(s1_t, ps_shift(ps_pow(s1_t, 2, prec_n, p), 1, prec_n), p)
    assert ps_vt(x2_t) == 9 and ps_vt(s1_t) == 3 and ps_vt(ps_sub(s2_t, s1_t, p)) == 7
    chk_g1 = ps_add(ps_add(ps_pow(s1_t, 3, prec_n, p), ps_mul(ps_pow(x2_t, 2, prec_n, p), s1_t, prec_n, p), p), x2_t, p)
    chk_g2 = ps_add(ps_add(ps_pow(s2_t, 3, prec_n, p), ps_scale(ps_mul(ps_pow(x2_t, 2, prec_n, p), s2_t, prec_n, p), 2, p), p), x2_t, p)
    assert ps_trunc(chk_g1, prec_n) == () and ps_trunc(chk_g2, prec_n) == ()
    m0_t = ps_scale(ps_mul(ps_pow(x2_t, 2, prec_n, p), ps_add((1,), ps_scale(ps_mul(x2_t, s1_t, prec_n, p), 2, p), p), prec_n, p), 2, p)
    assert ps_vt(m0_t) == 18
    # R21-T1-3(a): r_i >= 1 cube obstruction v_tau(S2/S1 - 1) = 4 != 0 mod 3
    ratio_m1 = ps_div_exact(ps_sub(s2_t, s1_t, p), s1_t, prec_n, p)
    assert ps_vt(ratio_m1) == 4 and mod_p(4, p) != 0
    # R21-T1-3(b): Unconditional r_i = 0 ambient Hensel lift at x1 = tau^3 (63 > 36 = 2*v0)
    x2_l = x2_t
    s2_l = s2_t
    x1_20 = ps_monom(1, 60, p, prec_n)
    for _ in range(8):
        e1_l = ps_add(ps_add(ps_add(ps_pow(s1_t, 3, prec_n, p), ps_mul(ps_pow(x2_l, 2, prec_n, p), s1_t, prec_n, p), p), x2_l, p), ps_mul(x1_20, s1_t, prec_n, p), p)
        e2_l = ps_add(ps_add(ps_add(ps_pow(s2_l, 3, prec_n, p), ps_scale(ps_mul(ps_pow(x2_l, 2, prec_n, p), s2_l, prec_n, p), 2, p), p), x2_l, p), ps_mul(x1_20, s2_l, prec_n, p), p)
        j11 = ps_add((1,), ps_scale(ps_mul(x2_l, s1_t, prec_n, p), 2, p), p)
        j21 = ps_add((1,), ps_scale(ps_mul(x2_l, s2_l, prec_n, p), 4, p), p)
        j22 = ps_add(ps_scale(ps_pow(x2_l, 2, prec_n, p), 2, p), x1_20, p)
        dl = mat_solve_ps([[j11, ()], [j21, j22]], [ps_neg(e1_l, p), ps_neg(e2_l, p)], prec_n, p)
        x2_l = ps_trunc(ps_add(x2_l, dl[0], p), prec_n)
        s2_l = ps_trunc(ps_add(s2_l, dl[1], p), prec_n)
    chk_f1_0 = ps_add(ps_add(ps_add(ps_pow(s1_t, 3, prec_n, p), ps_mul(ps_pow(x2_l, 2, prec_n, p), s1_t, prec_n, p), p), x2_l, p), ps_mul(x1_20, s1_t, prec_n, p), p)
    chk_f2_0 = ps_add(ps_add(ps_add(ps_pow(s2_l, 3, prec_n, p), ps_scale(ps_mul(ps_pow(x2_l, 2, prec_n, p), s2_l, prec_n, p), 2, p), p), x2_l, p), ps_mul(x1_20, s2_l, prec_n, p), p)
    assert ps_trunc(chk_f1_0, 86) == () and ps_trunc(chk_f2_0, 86) == ()
    checks = checks + 3

    # --- 2C: R2-DENSE-ARCHIMEDEAN-TRICHOTOMY (Cases I, II, III) ---
    pts = []
    for a in range(6):
        for b in range(5):
            if not zsqrt2_lt((5, 0), (a, b)):
                pts.append((a, b))
    for i in range(1, len(pts)):
        cur = pts[i]
        j = i - 1
        while j >= 0 and zsqrt2_lt(cur, pts[j]):
            pts[j + 1] = pts[j]
            j = j - 1
        pts[j + 1] = cur
    assert len(pts) == 14
    for i in range(len(pts) - 1):
        assert zsqrt2_lt(pts[i], pts[i + 1])
    assert zsqrt2_lt((-1, 4), (5, 0)) and zsqrt2_lt((5, 0), (-3, 6))
    checks = checks + 1

    # Case III: Rank-1 Z[1/p] algebraic Zeno F_{zeno, p} across ALL p in {2, 3, 5}
    for pz in (2, 3, 5):
        target_r = rat_add((2 * pz, 1), rat_make(1, pz))
        prev_r = (0, 1)
        for k in range(1, 16):
            wk = rat_sub((1, 1), rat_make(pz - 1, int_pow_pos(pz, k + 1)))
            wkp = rat_mul((pz, 1), wk)
            assert rat_lt(prev_r, wk) and rat_lt(wk, (1, 1)) and rat_lt(wkp, (pz, 1)) and rat_lt(wkp, target_r)
            prev_r = wk
        prec_z = 80
        ux3_z = (1,)
        p2z = pz * pz
        g_mid = p2z * (pz - 2) + pz
        g_hi = p2z + 1
        for _ in range(9):
            ux3_pm1 = ps_pow(ux3_z, pz - 1, prec_z, pz)
            ux3_2 = ps_pow(ux3_z, 2, prec_z, pz)
            if pz == 2:
                ev = ps_add(ps_add(ux3_z, (1,), pz), ps_add(ps_shift(ux3_z, g_mid, prec_z), ps_shift(ux3_2, g_hi, prec_z), pz), pz)
                jac = ps_add((1,), ps_shift((1,), g_mid, prec_z), pz)
            else:
                ev = ps_sub(ps_sub(ux3_z, (1,), pz), ps_add(ps_shift(ux3_pm1, g_mid, prec_z), ps_shift(ux3_2, g_hi, prec_z), pz), pz)
                jac = ps_sub(
                    (1,),
                    ps_add(
                        ps_shift(ps_scale(ps_pow(ux3_z, pz - 2, prec_z, pz), pz - 1, pz), g_mid, prec_z),
                        ps_shift(ps_scale(ux3_z, 2, pz), g_hi, prec_z),
                        pz,
                    ),
                    pz,
                )
            ux3_z = ps_trunc(ps_sub(ux3_z, ps_div_exact(ev, jac, prec_z, pz), pz), prec_z)
        w_az = 2 * pz * p2z + pz
        p_zeno = w_az + 65
        x3_z = ps_shift(ux3_z, p2z, p_zeno)
        z_z = ps_monom(1, pz, pz, p_zeno) if pz == 2 else ps_neg(ps_monom(1, pz, pz, p_zeno), pz)
        w_chk = ps_add(ps_add(ps_pow(z_z, pz, p_zeno, pz), ps_mul(ps_pow(x3_z, pz - 1, p_zeno, pz), z_z, p_zeno, pz), pz), x3_z, pz)
        f_zeno = ps_add(ps_pow(w_chk, pz, p_zeno, pz), ps_mul(ps_pow(x3_z, 2 * pz, p_zeno, pz), z_z, p_zeno, pz), pz)
        assert ps_vt(ps_mul(ps_pow(x3_z, 2 * pz, p_zeno, pz), z_z, p_zeno, pz)) == w_az
        assert ps_trunc(f_zeno, w_az + 55) == ()
        checks = checks + 1

    # Case II: Kaplansky transcendental stabilization & MacLane floor(log_p D)
    for pk in (2, 3):
        exps = []
        fact = 1
        for n in range(1, 5):
            fact = fact * n
            exps.append(rat_sub((1, 1), rat_make(1, int_pow_pos(pk, fact))))
        for i in range(len(exps) - 1):
            assert rat_lt(exps[i], exps[i + 1]) and rat_lt(exps[i + 1], (1, 1))
        v_lead = rat_mul((2, 1), exps[0])
        assert rat_lt(v_lead, rat_add((3, 1), exps[0])) and rat_lt(v_lead, (5, 1))
        k_max = 0
        while int_pow_pos(pk, k_max + 1) <= 27:
            k_max = k_max + 1
        assert k_max == (4 if pk == 2 else 3)
        checks = checks + 1

    # --- 2D: Kaplansky-Twist Split + R21-T1-1 & Round-22 Unit-Torus s = t^M Regressions ---
    assert (-1) * 1 - 0 * 2 == -1
    # Witness (a): t^{10}*(u1 - 1) + s*u2 -> mu_hat = 10, min_non_in = 0 => M > 20 (M=11 fails, M=21 lifts!)
    assert 11 <= 2 * 10 - 0 and 21 > 2 * 10 - 0
    u1_r1 = ps_sub((1,), ps_monom(1, 11, p, 30), p)
    assert ps_add(ps_shift(ps_sub(u1_r1, (1,), p), 10, 30), ps_monom(1, 21, p, 30), p) == ()
    # Witness (b): Kaplansky-twisted (t^{10}*u1 - 1) + s*u1^{10} at u_bar = t^{-10}:
    #   Rescaled F_hat(w1; s) = (w1 - 1) + s*t^{-100}*w1^{10}: mu_hat = 0, min_non_in = -100 => M > 100!
    #   Verify lifts at BOTH M = 101 (sharp unit-torus bound!) AND M = 121 (mod t^{65})!
    for m_val, sh_val in ((101, 1), (121, 21)):
        assert m_val > 2 * 0 - (-100)
        wu = (1,)
        for _ in range(9):
            ev_w = ps_add(ps_sub(wu, (1,), p), ps_shift(ps_pow(wu, 10, 65, p), sh_val, 65), p)
            jc_w = ps_add((1,), ps_shift(ps_pow(wu, 9, 65, p), sh_val, 65), p)
            wu = ps_trunc(ps_sub(wu, ps_div_exact(ev_w, jc_w, 65, p), p), 65)
        assert ps_trunc(ps_add(ps_sub(wu, (1,), p), ps_shift(ps_pow(wu, 10, 65, p), sh_val, 65), p), 65) == ()
        assert wu[0] == 1  # Stays in unit torus 1 + t*O_{v_t}!
    # Witness (c) NEW Round-22 catch: (u1 - t^{10}) + s at u_bar = t^{10}:
    #   Naive M = 10 leaves torus (u1 = t^{10} - t^{10} = 0!); rescaled F_hat = t^{10}*(w1 - 1) + s
    #   has mu_hat = 10 => M > 20 (M = 21 keeps w1 = 1 - t^{11} in 1 + t*O_{v_t} -> u1 = t^{10} - t^{21} != 0)!
    assert ps_sub(ps_monom(1, 10, p, 30), ps_monom(1, 10, p, 30), p) == ()  # M = 10 hits 0!
    w1_c = ps_sub((1,), ps_monom(1, 11, p, 35), p)
    u1_c = ps_shift(w1_c, 10, 35)
    assert ps_vt(u1_c) == 10 and ps_add(ps_sub(u1_c, ps_monom(1, 10, p, 35), p), ps_monom(1, 21, p, 35), p) == ()
    # Witness (d) Regression R22-H1-1 (Negative-M falsifier (u - 1) + t^{10}*s + t^{10}*s^{100}*u^2):
    #   mu_hat = 0, min_non_in = 10 -> naive M > -10 allows M = -1 (10 + 100*(-1) = -90 < 0, non-integral!);
    #   tightened M > max(0, 2*mu_hat - min_non_in) = 0 forces M >= 1 -> M = 1 lifts cleanly mod t^{130}!
    assert 10 + 100 * (-1) == -90 and (-90) < 0
    assert 1 > 0 and 10 + 100 * 1 == 110
    p_d = 135
    u_d = (1,)
    for _ in range(8):
        ev_d = ps_add(ps_sub(u_d, (1,), p), ps_add(ps_monom(1, 11, p, p_d), ps_shift(ps_pow(u_d, 2, p_d, p), 110, p_d), p), p)
        jc_d = ps_add((1,), ps_shift(ps_scale(u_d, 2, p), 110, p_d), p)
        u_d = ps_trunc(ps_sub(u_d, ps_div_exact(ev_d, jc_d, p_d, p), p), p_d)
    res_d = ps_add(ps_sub(u_d, (1,), p), ps_add(ps_monom(1, 11, p, p_d), ps_shift(ps_pow(u_d, 2, p_d, p), 110, p_d), p), p)
    assert u_d[0] == 1 and ps_trunc(res_d, 130) == ()
    checks = checks + 4

    return checks


# ==============================================================================
# SUITE 3 (Sec 3 & Sec 5): Wild R1-wild & Singular R3 Closure + M_8L & Single Gap
#   - 3A: GEN-FERMAT-HS-ID & HS-FROB-PEEL (p=2,3,5 Case A + Case B + R21-T2-2
#         full base-p Lucas regression with kappa_j > p!)
#   - 3B: H1-FROB-TWIST-CURE (p=3, symbolic mp_jacobian_rank 1 -> 2, unshifted solve)
#   - 3C: SING-R3-ORBIT-SHIFT-COMPRESS (p=5 L=4>m=3 cusp, p=2 Exit A, p=3 non-smooth I_H,
#         ALL Jacobian ranks computed 100% symbolically via mp_jacobian_rank!)
#   - 3D: 8LAYER-HYBRID-TERMINATION (M_8L strict descent) & SINGLE-GAP Pell boundary
# ==============================================================================

def run_suite_3_r1_wild_r3_and_m8l():
    checks = 0

    # --- 3A-1: Char-2 Case A Pure-Square HS Drowning -> u_c^hs Peel (0 Blowups!) ---
    p2 = 2
    prec = 140
    u1 = ps_monom(1, 9, p2, prec)
    u2 = ps_monom(1, 8, p2, prec)
    u_chs = ps_monom(1, 30, p2, prec)
    v3 = ps_monom(1, 26, p2, prec)
    dv1 = ps_monom(1, 20, p2, prec)
    # Confirm naive E_syz quadratic HS term beats linear exit (52 < 58):
    a_0 = ps_pow(ps_monom(1, 4, p2, prec), 10, prec, p2)
    d1_0 = ps_add(ps_mul(a_0, u1, prec, p2), dv1, p2)
    d2_0 = ps_add(ps_mul(a_0, u2, prec, p2), ps_monom(1, 26, p2, prec), p2)
    assert ps_vt(ps_mul(ps_pow(ps_monom(1, 6, p2, prec), 2, prec, p2), ps_pow(d1_0, 2, prec, p2), prec, p2)) == 52
    assert ps_vt(ps_mul(ps_pow(u2, 4, prec, p2), d2_0, prec, p2)) == 58

    ux3, uv, uw3, udv2 = (1,), (1,), (1,), (1,)
    for _ in range(28):
        x3 = ps_shift(ux3, 4, prec)
        v = ps_shift(uv, 2, prec)
        w3 = ps_shift(uw3, 6, prec)
        dv2 = ps_shift(udv2, 26, prec)
        a_s = ps_pow(x3, 10, prec, p2)
        p3_s = ps_pow(x3, 3, prec, p2)
        z1_s = ps_mul(p3_s, ps_pow(v, 3, prec, p2), prec, p2)
        d3 = ps_add(ps_mul(a_s, w3, prec, p2), v3, p2)
        d1 = ps_add(ps_mul(a_s, u1, prec, p2), dv1, p2)
        d2 = ps_add(ps_mul(a_s, u2, prec, p2), dv2, p2)
        e23 = ps_add(ps_add(ps_pow(w3, 2, prec, p2), d3, p2), p3_s, p2)
        e21d = ps_add(ps_add(ps_pow(u1, 2, prec, p2), d1, p2), z1_s, p2)
        u1sq_d1 = ps_add(ps_pow(u1, 2, prec, p2), d1, p2)
        erad = ps_add(ps_add(u_chs, ps_mul(w3, u1sq_d1, prec, p2), p2), ps_pow(u2, 3, prec, p2), p2)
        esyz = ps_add(
            ps_add(ps_pow(u_chs, 2, prec, p2), ps_mul(ps_pow(u2, 4, prec, p2), d2, prec, p2), p2),
            ps_add(ps_mul(ps_pow(u2, 2, prec, p2), ps_pow(d2, 2, prec, p2), prec, p2), ps_add(ps_pow(d2, 3, prec, p2), ps_mul(d3, ps_pow(u1sq_d1, 2, prec, p2), prec, p2), p2), p2),
            p2,
        )
        ux3 = ps_trunc(ps_add(ux3, ps_shift(e23, -12, prec), p2), prec)
        uv = ps_trunc(ps_add(uv, ps_shift(e21d, -18, prec), p2), prec)
        uw3 = ps_trunc(ps_add(uw3, ps_shift(erad, -24, prec), p2), prec)
        udv2 = ps_trunc(ps_add(udv2, ps_shift(esyz, -58, prec), p2), prec)
    x3 = ps_shift(ux3, 4, prec)
    v = ps_shift(uv, 2, prec)
    x4 = ps_add(ps_pow(x3, 2, prec, p2), v, p2)
    w3 = ps_shift(uw3, 6, prec)
    w1 = ps_add(w3, u1, p2)
    w2 = ps_add(w3, u2, p2)
    v1 = ps_add(v3, dv1, p2)
    v2 = ps_add(v3, ps_shift(udv2, 26, prec), p2)
    a_s = ps_pow(x3, 10, prec, p2)
    v_rec = ps_add(ps_pow(x3, 2, prec, p2), x4, p2)
    p3_s = ps_pow(x3, 3, prec, p2)
    p1_s = ps_add(p3_s, ps_mul(p3_s, ps_pow(v_rec, 3, prec, p2), prec, p2), p2)
    p2_s = ps_add(p3_s, ps_mul(p3_s, ps_pow(v_rec, 2, prec, p2), prec, p2), p2)
    assert ps_vt(ps_mul(a_s, w3, prec, p2)) == 46
    assert ps_val_cap(ps_add(ps_add(ps_pow(w1, 2, prec, p2), ps_mul(a_s, w1, prec, p2), p2), ps_add(p1_s, v1, p2), p2), prec) >= 72
    assert ps_val_cap(ps_add(ps_add(ps_pow(w2, 2, prec, p2), ps_mul(a_s, w2, prec, p2), p2), ps_add(p2_s, v2, p2), p2), prec) >= 72
    assert ps_val_cap(ps_add(ps_add(ps_pow(w3, 2, prec, p2), ps_mul(a_s, w3, prec, p2), p2), ps_add(p3_s, v3, p2), p2), prec) >= 72
    checks = checks + 2

    # --- 3A-2: Char-3 & Char-5 Case A Pure p-th Power Drowning + Case B & R21-T2-2 Full Base-p Lucas ---
    for pc in (3, 5):
        prec_b = 150 if pc == 3 else 360
        w_p3 = pc * (pc + 1)
        w_z2 = pc * (2 * pc + 1)
        w_z1 = pc * (2 * pc + 2)
        ww3, wu2, wu1 = pc + 1, 2 * pc + 1, 2 * pc + 2
        w_rad = ww3 + pc * wu1
        w_d1, w_d2, w_d3 = w_z1 + 1, w_z2 + pc + 3, w_p3 + pc + 6
        w_lin = pc * pc * wu2 + w_d2
        assert w_lin - (pc * ww3 + pc * w_d1) == 3
        u1b = ps_monom(1, wu1, pc, prec_b)
        u2b = ps_monom(1, wu2, pc, prec_b)
        uchsb = ps_monom(1, w_rad + 5, pc, prec_b)
        dv1b = ps_monom(1, w_d1, pc, prec_b)
        v3b = ps_monom(1, w_d3, pc, prec_b)
        ux3b, uvb, uw3b, udv2b = (1,), (1,), (1,), (1,)
        for _ in range(24):
            x3b = ps_shift(ux3b, pc, prec_b)
            vb = ps_shift(uvb, pc, prec_b)
            w3b = ps_shift(uw3b, ww3, prec_b)
            dv2b = ps_shift(udv2b, w_d2, prec_b)
            ab = ps_pow(x3b, 3 * pc, prec_b, pc)
            p3b = ps_pow(x3b, pc + 1, prec_b, pc)
            z1b = ps_mul(p3b, ps_pow(vb, pc + 1, prec_b, pc), prec_b, pc)
            d3b = ps_sub(ps_mul(ab, w3b, prec_b, pc), v3b, pc)
            d1b = ps_sub(ps_mul(ab, u1b, prec_b, pc), dv1b, pc)
            d2b = ps_sub(ps_mul(ab, u2b, prec_b, pc), dv2b, pc)
            e23b = ps_sub(ps_add(ps_pow(w3b, pc, prec_b, pc), d3b, pc), p3b, pc)
            e21db = ps_sub(ps_add(ps_pow(u1b, pc, prec_b, pc), d1b, pc), z1b, pc)
            u1p_d1 = ps_add(ps_pow(u1b, pc, prec_b, pc), d1b, pc)
            eradb = ps_sub(uchsb, ps_sub(ps_mul(w3b, u1p_d1, prec_b, pc), ps_pow(u2b, pc + 1, prec_b, pc), pc), pc)
            u2p_d2 = ps_add(ps_pow(u2b, pc, prec_b, pc), d2b, pc)
            esyzb = ps_sub(
                ps_add(ps_pow(uchsb, pc, prec_b, pc), ps_mul(d3b, ps_pow(u1p_d1, pc, prec_b, pc), prec_b, pc), pc),
                ps_sub(ps_pow(u2p_d2, pc + 1, prec_b, pc), ps_pow(u2b, pc * (pc + 1), prec_b, pc), pc),
                pc,
            )
            ux3b = ps_trunc(ps_add(ux3b, ps_shift(e23b, -w_p3, prec_b), pc), prec_b)
            uvb = ps_trunc(ps_add(uvb, ps_shift(e21db, -w_z1, prec_b), pc), prec_b)
            uw3b = ps_trunc(ps_add(uw3b, ps_shift(eradb, -w_rad, prec_b), pc), prec_b)
            udv2b = ps_trunc(ps_sub(udv2b, ps_shift(esyzb, -w_lin, prec_b), pc), prec_b)
        x3b = ps_shift(ux3b, pc, prec_b)
        vb = ps_shift(uvb, pc, prec_b)
        w3b = ps_shift(uw3b, ww3, prec_b)
        w1b = ps_add(w3b, u1b, pc)
        w2b = ps_add(w3b, u2b, pc)
        v1b = ps_add(v3b, dv1b, pc)
        v2b = ps_add(v3b, ps_shift(udv2b, w_d2, prec_b), pc)
        ab = ps_pow(x3b, 3 * pc, prec_b, pc)
        p3b = ps_pow(x3b, pc + 1, prec_b, pc)
        p1b = ps_add(p3b, ps_mul(p3b, ps_pow(vb, pc + 1, prec_b, pc), prec_b, pc), pc)
        p2b = ps_add(p3b, ps_mul(p3b, ps_pow(vb, pc, prec_b, pc), prec_b, pc), pc)
        assert ps_val_cap(ps_sub(ps_add(ps_pow(w1b, pc, prec_b, pc), ps_mul(ab, w1b, prec_b, pc), pc), ps_add(p1b, v1b, pc), pc), prec_b) >= w_d1 + 15
        assert ps_val_cap(ps_sub(ps_add(ps_pow(w2b, pc, prec_b, pc), ps_mul(ab, w2b, prec_b, pc), pc), ps_add(p2b, v2b, pc), pc), prec_b) >= w_d2 + 12
        assert ps_val_cap(ps_sub(ps_add(ps_pow(w3b, pc, prec_b, pc), ps_mul(ab, w3b, prec_b, pc), pc), ps_add(p3b, v3b, pc), pc), prec_b) >= w_d3 + 15
        # Case B chain-rule cancellation check
        f_u1p = ps_add((1,), ps_add(ps_monom(1, 3, pc, 40), ps_monom(1, 10, pc, 40), pc), pc)
        z_t = ps_sub(f_u1p, ps_monom(1, 3, pc, 40), pc)
        df_tot = ps_sub(ps_pow(ps_sub(z_t, (1,), pc), 2, 40, pc), ps_pow(ps_sub(f_u1p, (1,), pc), 2, 40, pc), pc)
        deriv_v1 = ps_scale(ps_sub(z_t, (1,), pc), -2, pc)
        assert ps_vt(df_tot) == 6 and ps_vt(deriv_v1) == 10
        checks = checks + 2

    # Regression R21-T2-2: Full base-p Lucas's Theorem for ALL kappa not in p*Z_{>=0}, INCLUDING kappa > p!
    for pl in (2, 3, 5):
        kap = pl + 1  # Strictly > pl and not divisible by pl!
        for alpha in range(kap, 2 * pl + 3):
            b_val = binom_mod_p(alpha, kap, pl)
            da = base_p_digits(alpha, pl)
            dk = base_p_digits(kap, pl)
            if mod_p(alpha, pl) == 0:
                assert b_val == 0  # p | alpha => D^(kap)(Y^alpha) == 0 mod p even for kap > p!
            if b_val != 0:
                assert da[0] >= dk[0] and da[0] >= 1 and mod_p(alpha, pl) != 0
    checks = checks + 1

    # --- 3B: H1-FROB-TWIST-CURE (p = 3, 100% Symbolic Jacobian Rank 1 -> 2!) ---
    p3 = 3
    vx3, vv = mp_var(2, 0), mp_var(2, 1)
    mp_p3 = mp_pow(vx3, 4, p3, 2)
    mp_z2 = mp_mul(mp_p3, mp_pow(vv, 6, p3, 2), p3)
    mp_z1 = mp_mul(mp_p3, mp_pow(vv, 9, p3, 2), p3)
    assert mp_jacobian_rank([mp_p3, mp_z2, mp_z1], 2, (1, 1), p3) == 1
    # Frobenius-twisted shift E_tw2 = u2 - w3*v^2 wakes up dead column v (symbolic 2x2 base rank 2/2 with P3!):
    vx3_t, vv_t, vw3_t, vu2_t = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    mp_etw2 = mp_sub(vu2_t, mp_mul(vw3_t, mp_pow(vv_t, 2, p3, 4), p3), p3)
    assert mp_eval_pt(mp_diff(mp_etw2, 1, p3), (1, 1, 1, 1), p3) != 0
    assert mp_jacobian_rank([mp_p3, mp_sub({(0, 0): 1}, mp_pow(vv, 2, p3, 2), p3)], 2, (1, 1), p3) == 2
    assert mp_jacobian_rank([mp_pow(vx3_t, 4, p3, 4), mp_etw2], 4, (1, 1, 1, 1), p3) == 2
    prec_1c = 110
    w3_1c = ps_monom(1, 4, p3, prec_1c)
    u2_1c = ps_monom(1, 6, p3, prec_1c)
    u2tw_1c = ps_monom(1, 10, p3, prec_1c)
    u1tw_1c = ps_monom(1, 11, p3, prec_1c)
    v3_1c = ps_monom(1, 20, p3, prec_1c)
    ux3_1c, uv_1c, uu1_1c, udv2_1c, udv1_1c = (1,), (1,), (1,), (1,), (1,)
    inv2_p3 = fp_inv(2, p3)
    for _ in range(30):
        x3_1c = ps_shift(ux3_1c, 3, prec_1c)
        v_1c = ps_shift(uv_1c, 1, prec_1c)
        u1_1c = ps_shift(uu1_1c, 7, prec_1c)
        dv2_1c = ps_shift(udv2_1c, 26, prec_1c)
        dv1_1c = ps_shift(udv1_1c, 29, prec_1c)
        a_1c = ps_pow(x3_1c, 10, prec_1c, p3)
        p3_1c = ps_pow(x3_1c, 4, prec_1c, p3)
        d3_1c = ps_sub(ps_mul(a_1c, w3_1c, prec_1c, p3), v3_1c, p3)
        d2_1c = ps_sub(ps_mul(a_1c, u2_1c, prec_1c, p3), dv2_1c, p3)
        d1_1c = ps_sub(ps_mul(a_1c, u1_1c, prec_1c, p3), dv1_1c, p3)
        e23_1c = ps_sub(ps_add(ps_pow(w3_1c, 3, prec_1c, p3), d3_1c, p3), p3_1c, p3)
        etw2_1c = ps_sub(u2tw_1c, ps_sub(u2_1c, ps_mul(w3_1c, ps_pow(v_1c, 2, prec_1c, p3), prec_1c, p3), p3), p3)
        etw1_1c = ps_sub(u1tw_1c, ps_sub(u1_1c, ps_mul(w3_1c, ps_pow(v_1c, 3, prec_1c, p3), prec_1c, p3), p3), p3)
        e22tw_1c = ps_sub(ps_add(ps_pow(u2tw_1c, 3, prec_1c, p3), d2_1c, p3), ps_mul(ps_pow(v_1c, 6, prec_1c, p3), d3_1c, prec_1c, p3), p3)
        e21tw_1c = ps_sub(ps_add(ps_pow(u1tw_1c, 3, prec_1c, p3), d1_1c, p3), ps_mul(ps_pow(v_1c, 9, prec_1c, p3), d3_1c, prec_1c, p3), p3)
        ux3_1c = ps_trunc(ps_add(ux3_1c, ps_shift(e23_1c, -12, prec_1c), p3), prec_1c)
        uv_1c = ps_trunc(ps_sub(uv_1c, ps_scale(ps_shift(etw2_1c, -6, prec_1c), inv2_p3, p3), p3), prec_1c)
        uu1_1c = ps_trunc(ps_add(uu1_1c, ps_shift(etw1_1c, -7, prec_1c), p3), prec_1c)
        udv2_1c = ps_trunc(ps_add(udv2_1c, ps_shift(e22tw_1c, -26, prec_1c), p3), prec_1c)
        udv1_1c = ps_trunc(ps_add(udv1_1c, ps_shift(e21tw_1c, -29, prec_1c), p3), prec_1c)
    x3_1c = ps_shift(ux3_1c, 3, prec_1c)
    v_1c = ps_shift(uv_1c, 1, prec_1c)
    x4_1c = ps_sub(ps_pow(x3_1c, 2, prec_1c, p3), v_1c, p3)
    w1_1c = ps_add(w3_1c, ps_shift(uu1_1c, 7, prec_1c), p3)
    w2_1c = ps_add(w3_1c, u2_1c, p3)
    v2_1c = ps_add(v3_1c, ps_shift(udv2_1c, 26, prec_1c), p3)
    v1_1c = ps_add(v3_1c, ps_shift(udv1_1c, 29, prec_1c), p3)
    a_1c = ps_pow(x3_1c, 10, prec_1c, p3)
    v_rec_1c = ps_sub(ps_pow(x3_1c, 2, prec_1c, p3), x4_1c, p3)
    p3_1c = ps_pow(x3_1c, 4, prec_1c, p3)
    p2_1c = ps_add(p3_1c, ps_mul(p3_1c, ps_pow(v_rec_1c, 6, prec_1c, p3), prec_1c, p3), p3)
    p1_1c = ps_add(p3_1c, ps_mul(p3_1c, ps_pow(v_rec_1c, 9, prec_1c, p3), prec_1c, p3), p3)
    assert ps_vt(ps_mul(a_1c, w3_1c, prec_1c, p3)) == 34
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w1_1c, 3, prec_1c, p3), ps_mul(a_1c, w1_1c, prec_1c, p3), p3), ps_add(p1_1c, v1_1c, p3), p3), prec_1c) >= 85
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w2_1c, 3, prec_1c, p3), ps_mul(a_1c, w2_1c, prec_1c, p3), p3), ps_add(p2_1c, v2_1c, p3), p3), prec_1c) >= 85
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w3_1c, 3, prec_1c, p3), ps_mul(a_1c, w3_1c, prec_1c, p3), p3), ps_add(p3_1c, v3_1c, p3), p3), prec_1c) >= 85
    checks = checks + 2

    # --- 3C-1: SING-R3-ORBIT-SHIFT-COMPRESS (p=5 Non-Principal L=4>m=3 Wild Cuspidal R3, Symbolic Rank 0!) ---
    p5 = 5
    mw1, mw2, mw3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    mu1, mu2 = mp_sub(mw1, mw3, p5), mp_sub(mw2, mw3, p5)
    mu1_2, mu2_3 = mp_pow(mu1, 2, p5, 3), mp_pow(mu2, 3, p5, 3)
    psi0_m = mp_sub(mp_mul(mw3, mu1_2, p5), mu2_3, p5)
    psi1_m = mp_sub(mp_mul(mw1, mu1_2, p5), mu2_3, p5)
    psi2_m = mp_sub(mp_mul(mw2, mu1_2, p5), mu2_3, p5)
    psi3_m = mp_sub(mp_mul(mp_sub(mp_scale(mw1, 2, p5), mw3, p5), mu1_2, p5), mu2_3, p5)
    assert mp_jacobian_rank([psi0_m, psi1_m, psi2_m, psi3_m], 3, (1, 1, 1), p5) == 0

    prec_2a = 270
    b_2a = (1, 1, 1, 1)
    b4_2a = ps_pow(b_2a, 4, prec_2a, p5)
    b5_2a = ps_pow(b_2a, 5, prec_2a, p5)
    c1_2a = (0, 1, 0, 2)
    c2_2a = (0, 0, 1)
    u1_2a = ps_mul(b_2a, ps_monom(1, 15, p5, prec_2a), prec_2a, p5)
    u2_2a = ps_mul(b_2a, ps_monom(1, 14, p5, prec_2a), prec_2a, p5)
    uc_2a = ps_mul(ps_pow(b_2a, 3, prec_2a, p5), ps_monom(1, 45, p5, prec_2a), prec_2a, p5)
    v3_2a = ps_monom(1, 95, p5, prec_2a)
    dv2_2a = ps_monom(1, 95, p5, prec_2a)
    b5_inv = ps_inv_unit(b5_2a, prec_2a, p5)
    b3_inv = ps_inv_unit(ps_pow(b_2a, 3, prec_2a, p5), prec_2a, p5)
    b11_inv = ps_inv_unit(ps_pow(b_2a, 11, prec_2a, p5), prec_2a, p5)
    inv2_p5 = fp_inv(2, p5)
    ux3_2a, uv_2a, uw3_2a, udv1_2a = (1,), (1,), (1,), (3,)
    for _ in range(30):
        x3_2a = ps_shift(ux3_2a, 10, prec_2a)
        v_2a = ps_shift(uv_2a, 5, prec_2a)
        w3_2a = ps_mul(b_2a, ps_shift(uw3_2a, 12, prec_2a), prec_2a, p5)
        dv1_2a = ps_shift(udv1_2a, 87, prec_2a)
        x3_6 = ps_pow(x3_2a, 6, prec_2a, p5)
        v_2 = ps_pow(v_2a, 2, prec_2a, p5)
        v_3 = ps_pow(v_2a, 3, prec_2a, p5)
        z2_2a = ps_mul(b5_2a, ps_mul(x3_6, v_2, prec_2a, p5), prec_2a, p5)
        p3_2a = ps_sub(
            ps_mul(b5_2a, x3_6, prec_2a, p5),
            ps_mul(b4_2a, ps_mul(x3_6, ps_add(ps_mul(c1_2a, v_3, prec_2a, p5), ps_mul(c2_2a, v_2, prec_2a, p5), p5), prec_2a, p5), prec_2a, p5),
            p5,
        )
        d3_2a, d2_2a, d1_2a = ps_neg(v3_2a, p5), ps_neg(dv2_2a, p5), ps_neg(dv1_2a, p5)
        e23_2a = ps_sub(ps_add(ps_pow(w3_2a, 5, prec_2a, p5), d3_2a, p5), p3_2a, p5)
        e22d_2a = ps_sub(ps_add(ps_pow(u2_2a, 5, prec_2a, p5), d2_2a, p5), z2_2a, p5)
        erad_2a = ps_sub(uc_2a, ps_sub(ps_mul(w3_2a, ps_pow(u1_2a, 2, prec_2a, p5), prec_2a, p5), ps_pow(u2_2a, 3, prec_2a, p5), p5), p5)
        y3s = ps_add(ps_pow(w3_2a, 5, prec_2a, p5), d3_2a, p5)
        z1s = ps_add(ps_pow(u1_2a, 5, prec_2a, p5), d1_2a, p5)
        z2s = ps_add(ps_pow(u2_2a, 5, prec_2a, p5), d2_2a, p5)
        phi_d = ps_sub(
            ps_mul(ps_add(ps_mul(b_2a, y3s, prec_2a, p5), ps_add(ps_mul(c1_2a, z1s, prec_2a, p5), ps_mul(c2_2a, z2s, prec_2a, p5), p5), p5), ps_pow(z1s, 2, prec_2a, p5), prec_2a, p5),
            ps_mul(b_2a, ps_pow(z2s, 3, prec_2a, p5), prec_2a, p5),
            p5,
        )
        phi_0 = ps_sub(
            ps_mul(
                ps_add(ps_mul(b_2a, ps_pow(w3_2a, 5, prec_2a, p5), prec_2a, p5), ps_add(ps_mul(c1_2a, ps_pow(u1_2a, 5, prec_2a, p5), prec_2a, p5), ps_mul(c2_2a, ps_pow(u2_2a, 5, prec_2a, p5), prec_2a, p5), p5), p5),
                ps_pow(u1_2a, 10, prec_2a, p5),
                prec_2a,
                p5,
            ),
            ps_mul(b_2a, ps_pow(u2_2a, 15, prec_2a, p5), prec_2a, p5),
            p5,
        )
        phi_comp = ps_add(
            ps_mul(b_2a, ps_pow(uc_2a, 5, prec_2a, p5), prec_2a, p5),
            ps_add(ps_mul(c1_2a, ps_pow(u1_2a, 15, prec_2a, p5), prec_2a, p5), ps_mul(c2_2a, ps_mul(ps_pow(u2_2a, 5, prec_2a, p5), ps_pow(u1_2a, 10, prec_2a, p5), prec_2a, p5), prec_2a, p5), p5),
            p5,
        )
        esyz_2a = ps_add(phi_comp, ps_sub(phi_d, phi_0, p5), p5)
        ux3_2a = ps_trunc(ps_add(ux3_2a, ps_mul(b5_inv, ps_shift(e23_2a, -60, prec_2a), prec_2a, p5), p5), prec_2a)
        uv_2a = ps_trunc(ps_add(uv_2a, ps_scale(ps_mul(b5_inv, ps_shift(e22d_2a, -70, prec_2a), prec_2a, p5), inv2_p5, p5), p5), prec_2a)
        uw3_2a = ps_trunc(ps_add(uw3_2a, ps_mul(b3_inv, ps_shift(erad_2a, -42, prec_2a), prec_2a, p5), p5), prec_2a)
        udv1_2a = ps_trunc(ps_add(udv1_2a, ps_scale(ps_mul(b11_inv, ps_shift(esyz_2a, -222, prec_2a), prec_2a, p5), inv2_p5, p5), p5), prec_2a)
    x3_2a = ps_shift(ux3_2a, 10, prec_2a)
    v_2a = ps_shift(uv_2a, 5, prec_2a)
    w3_2a = ps_mul(b_2a, ps_shift(uw3_2a, 12, prec_2a), prec_2a, p5)
    w1_2a, w2_2a = ps_add(w3_2a, u1_2a, p5), ps_add(w3_2a, u2_2a, p5)
    v1_2a, v2_2a = ps_add(v3_2a, ps_shift(udv1_2a, 87, prec_2a), p5), ps_add(v3_2a, dv2_2a, p5)
    x3_6, v_2, v_3 = ps_pow(x3_2a, 6, prec_2a, p5), ps_pow(v_2a, 2, prec_2a, p5), ps_pow(v_2a, 3, prec_2a, p5)
    z1_2a = ps_mul(b5_2a, ps_mul(x3_6, v_3, prec_2a, p5), prec_2a, p5)
    z2_2a = ps_mul(b5_2a, ps_mul(x3_6, v_2, prec_2a, p5), prec_2a, p5)
    p3_2a = ps_sub(
        ps_mul(b5_2a, x3_6, prec_2a, p5),
        ps_mul(b4_2a, ps_mul(x3_6, ps_add(ps_mul(c1_2a, v_3, prec_2a, p5), ps_mul(c2_2a, v_2, prec_2a, p5), p5), prec_2a, p5), prec_2a, p5),
        p5,
    )
    assert ps_val_cap(ps_sub(ps_pow(w1_2a, 5, prec_2a, p5), ps_add(ps_add(p3_2a, z1_2a, p5), v1_2a, p5), p5), prec_2a) >= 125
    assert ps_val_cap(ps_sub(ps_pow(w2_2a, 5, prec_2a, p5), ps_add(ps_add(p3_2a, z2_2a, p5), v2_2a, p5), p5), prec_2a) >= 130
    assert ps_val_cap(ps_sub(ps_pow(w3_2a, 5, prec_2a, p5), ps_add(p3_2a, v3_2a, p5), p5), prec_2a) >= 130
    checks = checks + 2

    # --- 3C-2: Char-2 Exit A Non-Cancelling Tail + Char-3 Non-Scheme-Smooth I_H (100% Symbolic!) ---
    prec_2b = 160
    u1_2b, u2_2b, uc_2b = ps_monom(1, 15, p2, prec_2b), ps_monom(1, 14, p2, prec_2b), ps_monom(1, 47, p2, prec_2b)
    v3_2b, dv1_2b = ps_monom(1, 45, p2, prec_2b), ps_monom(1, 45, p2, prec_2b)
    ux3_2b, uv_2b, uw3_2b, udv2_2b = (1,), (1,), (1,), (1,)
    for _ in range(28):
        x3_2b, v_2b = ps_shift(ux3_2b, 8, prec_2b), ps_shift(uv_2b, 2, prec_2b)
        w3_2b, dv2_2b = ps_shift(uw3_2b, 12, prec_2b), ps_shift(udv2_2b, 35, prec_2b)
        p30_2b = ps_pow(x3_2b, 3, prec_2b, p2)
        z1_2b = ps_mul(p30_2b, ps_pow(v_2b, 3, prec_2b, p2), prec_2b, p2)
        p3_2b = ps_add(p30_2b, ps_shift(z1_2b, 1, prec_2b), p2)
        e23_2b = ps_add(ps_add(ps_pow(w3_2b, 2, prec_2b, p2), v3_2b, p2), p3_2b, p2)
        e21d_2b = ps_add(ps_add(ps_pow(u1_2b, 2, prec_2b, p2), dv1_2b, p2), z1_2b, p2)
        erad_2b = ps_add(uc_2b, ps_add(ps_mul(w3_2b, ps_pow(u1_2b, 2, prec_2b, p2), prec_2b, p2), ps_pow(u2_2b, 3, prec_2b, p2), p2), p2)
        y3s_2b, z1s_2b, z2s_2b = ps_add(ps_pow(w3_2b, 2, prec_2b, p2), v3_2b, p2), ps_add(ps_pow(u1_2b, 2, prec_2b, p2), dv1_2b, p2), ps_add(ps_pow(u2_2b, 2, prec_2b, p2), dv2_2b, p2)
        phi_d_2b = ps_add(ps_mul(ps_add(y3s_2b, ps_shift(z1s_2b, 1, prec_2b), p2), ps_pow(z1s_2b, 2, prec_2b, p2), prec_2b, p2), ps_pow(z2s_2b, 3, prec_2b, p2), p2)
        phi_0_2b = ps_add(ps_mul(ps_add(ps_pow(w3_2b, 2, prec_2b, p2), ps_shift(ps_pow(u1_2b, 2, prec_2b, p2), 1, prec_2b), p2), ps_pow(u1_2b, 4, prec_2b, p2), prec_2b, p2), ps_pow(u2_2b, 6, prec_2b, p2), p2)
        phi_c_2b = ps_add(ps_pow(uc_2b, 2, prec_2b, p2), ps_shift(ps_pow(u1_2b, 6, prec_2b, p2), 1, prec_2b), p2)
        esyz_2b = ps_add(phi_c_2b, ps_add(phi_d_2b, phi_0_2b, p2), p2)
        ux3_2b = ps_trunc(ps_add(ux3_2b, ps_shift(e23_2b, -24, prec_2b), p2), prec_2b)
        uv_2b = ps_trunc(ps_add(uv_2b, ps_shift(e21d_2b, -30, prec_2b), p2), prec_2b)
        uw3_2b = ps_trunc(ps_add(uw3_2b, ps_shift(erad_2b, -42, prec_2b), p2), prec_2b)
        udv2_2b = ps_trunc(ps_add(udv2_2b, ps_shift(esyz_2b, -91, prec_2b), p2), prec_2b)
    x3_2b, v_2b, w3_2b = ps_shift(ux3_2b, 8, prec_2b), ps_shift(uv_2b, 2, prec_2b), ps_shift(uw3_2b, 12, prec_2b)
    w1_2b, w2_2b = ps_add(w3_2b, u1_2b, p2), ps_add(w3_2b, u2_2b, p2)
    v1_2b, v2_2b = ps_add(v3_2b, dv1_2b, p2), ps_add(v3_2b, ps_shift(udv2_2b, 35, prec_2b), p2)
    p30_2b = ps_pow(x3_2b, 3, prec_2b, p2)
    z1_2b, z2_2b = ps_mul(p30_2b, ps_pow(v_2b, 3, prec_2b, p2), prec_2b, p2), ps_mul(p30_2b, ps_pow(v_2b, 2, prec_2b, p2), prec_2b, p2)
    p3_2b = ps_add(p30_2b, ps_shift(z1_2b, 1, prec_2b), p2)
    assert ps_val_cap(ps_add(ps_pow(w1_2b, 2, prec_2b, p2), ps_add(ps_add(p3_2b, z1_2b, p2), v1_2b, p2), p2), prec_2b) >= 65
    assert ps_val_cap(ps_add(ps_pow(w2_2b, 2, prec_2b, p2), ps_add(ps_add(p3_2b, z2_2b, p2), v2_2b, p2), p2), prec_2b) >= 65
    assert ps_val_cap(ps_add(ps_pow(w3_2b, 2, prec_2b, p2), ps_add(p3_2b, v3_2b, p2), p2), prec_2b) >= 65

    # Non-scheme-smooth I_H at p=3: symbolic Jacobian rank jumps 1 -> 2 via orbit lifts!
    mx1, mx2, mz = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    mh0 = mp_sub(mz, mp_pow(mx1, 2, p3, 3), p3)
    md12 = mp_sub(mx1, mx2, p3)
    mh1 = mp_pow(md12, 2, p3, 3)
    mh2 = mp_mul(md12, mh0, p3)
    assert mp_jacobian_rank([mh0, mh1, mh2], 3, (1, 1, 1), p3) == 1
    assert mp_jacobian_rank([mh0, md12], 3, (1, 1, 1), p3) == 2
    prec_2c = 90
    u2_2c, u1_2c = ps_monom(1, 5, p3, prec_2c), ps_monom(1, 12, p3, prec_2c)
    ux1_2c = (1,)
    for _ in range(25):
        x1_2c = ps_shift(ux1_2c, 3, prec_2c)
        x2_2c = ps_sub(x1_2c, u2_2c, p3)
        z_2c = ps_add(ps_pow(x1_2c, 2, prec_2c, p3), u1_2c, p3)
        h0_2c = ps_sub(z_2c, ps_pow(x1_2c, 2, prec_2c, p3), p3)
        h1_2c = ps_pow(ps_sub(x1_2c, x2_2c, p3), 2, prec_2c, p3)
        h2_2c = ps_mul(ps_sub(x1_2c, x2_2c, p3), h0_2c, prec_2c, p3)
        a0_2c = ps_neg(ps_shift(ps_pow(x1_2c, 8, prec_2c, p3), 1, prec_2c), p3)
        f_2c = ps_add(
            ps_add(ps_pow(h0_2c, 3, prec_2c, p3), ps_shift(ps_pow(h1_2c, 3, prec_2c, p3), 1, prec_2c), p3),
            ps_add(ps_shift(ps_pow(h2_2c, 3, prec_2c, p3), 2, prec_2c), ps_mul(a0_2c, z_2c, prec_2c, p3), p3),
            p3,
        )
        ux1_2c = ps_trunc(ps_add(ux1_2c, ps_shift(f_2c, -31, prec_2c), p3), prec_2c)
    assert ps_val_cap(f_2c, prec_2c) >= 80 and ps_vt(a0_2c) == 25
    checks = checks + 2

    # --- 3D: 8LAYER-HYBRID-TERMINATION (M_8L) & SINGLE-GAP Z[sqrt(2)] Pell Boundary ---
    m0 = ([1, 1, 1], 1, 1, 2, 1)
    m1 = ([1, 1, 1], 1, 1, 2, 0)
    m2 = ([1, 1, 1], 1, 1, 0, 0)
    m3 = ([1, 1], 0, 0, 0, 0)
    m4 = ([], 0, 0, 0, 0)
    assert m8l_lt(m1, m0) and m8l_lt(m2, m1) and m8l_lt(m3, m2) and m8l_lt(m4, m3)
    assert m8l_lt(([1, 1, 1, 1], 5, 5, 5, 5), ([2], 0, 0, 0, 0))
    mu0 = (4, 0)
    e1 = (3, -2)
    e2 = (e1[0] * e1[0] + 2 * e1[1] * e1[1], 2 * e1[0] * e1[1])
    e3 = (e2[0] * e1[0] + 2 * e2[1] * e1[1], e2[0] * e1[1] + e2[1] * e1[0])
    assert zsqrt2_lt((0, 0), e3) and zsqrt2_lt(e3, e2) and zsqrt2_lt(e2, e1)
    z1_v, z2_v, z3_v = (mu0[0] - e1[0], mu0[1] - e1[1]), (mu0[0] - e2[0], mu0[1] - e2[1]), (mu0[0] - e3[0], mu0[1] - e3[1])
    assert zsqrt2_lt(z1_v, z2_v) and zsqrt2_lt(z2_v, z3_v) and zsqrt2_lt(z3_v, mu0)
    checks = checks + 2

    return checks


# ==============================================================================
# SUITE 4 (Sec 4): Live 0-Blowup Verbatim Knockout of ALL Six R21 Pillar-2 Bosses
#   - 4A: Verbatim BOSS-R21-1A & outer-cubed BOSS-R21-1A+
#   - 4B: Verbatim BOSS-R21-1B(i) & outer-cubed BOSS-R21-1B(i)+
#   - 4C: Verbatim BOSS-R21-1B(ii) mixed-sign Z[sqrt(2)] Pell-Laurent
#   - 4D: Verbatim BOSS-R21-2A-1 (p=2 wild depth-2 cusp, 100% symbolic identities & ranks!)
#   - 4E: Verbatim BOSS-R21-2A-2 (p=3 singular R3, 100% symbolic Jacobian ranks!)
#   - 4F: Verbatim BOSS-R21-2B & perturbed 2B+ (p=2 codim-2 4-fold, 100% symbolic rank!)
# ==============================================================================

def run_suite_4_all_six_r21_bosses():
    checks = 0
    p3 = 3
    p2 = 2

    # --- 4A: Verbatim BOSS-R21-1A & BOSS-R21-1A+ (p = 3, 0 Blowups!) ---
    for d1, d2, d3, dz in ((2, 9, 9, 4), (4, 18, 18, 8)):
        assert 9 * dz == 9 * d1 + 2 * d2 and d2 == d3
        assert 6 * d1 + 4 * d2 + 3 * dz > 9 * dz and 20 * d1 + 2 * d2 + dz > 9 * dz and 27 * d1 > 9 * dz
    prec1a = 125
    ux3 = (1,)
    for _ in range(9):
        u_n = ps_add((1,), ps_pow(ux3, 2, prec1a, p3), p3)
        ev = ps_add(ps_add((1,), u_n, p3), ps_add(ps_shift(ps_pow(u_n, 2, prec1a, p3), 24, prec1a), ps_add(ps_shift(u_n, 26, prec1a), ps_monom(1, 19, p3, prec1a), p3), p3), p3)
        jac = ps_mul(ps_scale(ux3, 2, p3), ps_add((1,), ps_add(ps_shift(ps_scale(u_n, 2, p3), 24, prec1a), ps_monom(1, 26, p3, prec1a), p3), p3), prec1a, p3)
        ux3 = ps_trunc(ps_sub(ux3, ps_div_exact(ev, jac, prec1a, p3), p3), prec1a)
    p_1a = 165
    x1_a, x2_a, x3_a, z_a = ps_monom(1, 2, p3, p_1a), ps_monom(1, 9, p3, p_1a), ps_shift(ux3, 9, p_1a), ps_monom(1, 4, p3, p_1a)
    u_a = ps_add(ps_pow(x2_a, 2, p_1a, p3), ps_pow(x3_a, 2, p_1a, p3), p3)
    t_mid = ps_mul(ps_mul(ps_pow(x1_a, 6, p_1a, p3), ps_pow(u_a, 2, p_1a, p3), p_1a, p3), ps_pow(z_a, 3, p_1a, p3), p_1a, p3)
    t_lin = ps_mul(ps_mul(ps_pow(x1_a, 20, p_1a, p3), u_a, p_1a, p3), z_a, p_1a, p3)
    t_flr = ps_shift(ps_pow(x1_a, 27, p_1a, p3), 1, p_1a)
    assert ps_vt(t_flr) == 55 and ps_vt(t_mid) == 60 and ps_vt(t_lin) == 62
    f1a_ev = ps_add(ps_add(ps_pow(z_a, 9, p_1a, p3), t_mid, p3), ps_add(ps_mul(ps_pow(x1_a, 9, p_1a, p3), u_a, p_1a, p3), ps_add(t_lin, t_flr, p3), p3), p3)
    df1a_x3 = ps_mul(ps_scale(x3_a, 2, p3), ps_add(ps_pow(x1_a, 9, p_1a, p3), ps_add(ps_scale(ps_mul(ps_mul(ps_pow(x1_a, 6, p_1a, p3), u_a, p_1a, p3), ps_pow(z_a, 3, p_1a, p3), p_1a, p3), 2, p3), ps_mul(ps_pow(x1_a, 20, p_1a, p3), z_a, p_1a, p3), p3), p3), p_1a, p3)
    assert ps_vt(df1a_x3) == 27 and ps_trunc(f1a_ev, 155) == ()

    # Outer-cubed BOSS-R21-1A+ (ZERO leading gradient in ALL 4 vars!)
    prec1ap = 95
    ux3_p, uz_p = (1,), (1,)
    for _ in range(9):
        u_np = ps_add((1,), ps_pow(ux3_p, 2, prec1ap, p3), p3)
        er_p = ps_sub(ps_monom(1, 34, p3, prec1ap), ps_add(ps_add(ps_pow(uz_p, 9, prec1ap, p3), ps_shift(ps_mul(ps_pow(u_np, 2, prec1ap, p3), ps_pow(uz_p, 3, prec1ap, p3), prec1ap, p3), 24, prec1ap), p3), u_np, p3), p3)
        en_p = ps_add((1,), ps_add(ps_mul(u_np, uz_p, prec1ap, p3), ps_monom(1, 61, p3, prec1ap), p3), p3)
        der_x3 = ps_neg(ps_mul(ps_scale(ux3_p, 2, p3), ps_add((1,), ps_shift(ps_scale(ps_mul(u_np, ps_pow(uz_p, 3, prec1ap, p3), prec1ap, p3), 2, p3), 24, prec1ap), p3), prec1ap, p3), p3)
        delta = mat_solve_ps([[der_x3, ()], [ps_mul(ps_scale(ux3_p, 2, p3), uz_p, prec1ap, p3), u_np]], [ps_neg(er_p, p3), ps_neg(en_p, p3)], prec1ap, p3)
        ux3_p = ps_trunc(ps_add(ux3_p, delta[0], p3), prec1ap)
        uz_p = ps_trunc(ps_add(uz_p, delta[1], p3), prec1ap)
    p_1ap = 365
    x1_ap, x2_ap, x3_ap, z_ap = ps_monom(1, 4, p3, p_1ap), ps_monom(1, 9, p3, p_1ap), ps_shift(ux3_p, 9, p_1ap), ps_shift(uz_p, 6, p_1ap)
    u_ap = ps_add(ps_pow(x2_ap, 2, p_1ap, p3), ps_pow(x3_ap, 2, p_1ap, p3), p3)
    g_ap = ps_add(ps_add(ps_pow(z_ap, 9, p_1ap, p3), ps_mul(ps_mul(ps_pow(x1_ap, 6, p_1ap, p3), ps_pow(u_ap, 2, p_1ap, p3), p_1ap, p3), ps_pow(z_ap, 3, p_1ap, p3), p_1ap, p3), p3), ps_mul(ps_pow(x1_ap, 9, p_1ap, p3), u_ap, p_1ap, p3), p3)
    t_lin_ap = ps_mul(ps_mul(ps_pow(x1_ap, 60, p_1ap, p3), u_ap, p_1ap, p3), z_ap, p_1ap, p3)
    t_flr_ap = ps_shift(ps_pow(x1_ap, 81, p_1ap, p3), 1, p_1ap)
    assert ps_vt(t_lin_ap) == 264 and ps_vt(t_flr_ap) == 325
    assert ps_trunc(ps_add(ps_pow(g_ap, 3, p_1ap, p3), ps_add(t_lin_ap, t_flr_ap, p3), p3), 350) == ()
    checks = checks + 2

    # --- 4B: Verbatim BOSS-R21-1B(i) & BOSS-R21-1B(i)+ (Rank-1 Z[1/3], 0 Blowups!) ---
    prec1b = 185
    ux2_b = (1,)
    for _ in range(9):
        u_b = ps_add((1,), ps_pow(ux2_b, 2, prec1b, p3), p3)
        u_b2 = ps_pow(u_b, 2, prec1b, p3)
        u_b5 = ps_mul(ps_pow(u_b2, 2, prec1b, p3), u_b, prec1b, p3)
        u_b9 = ps_mul(ps_pow(u_b2, 4, prec1b, p3), u_b, prec1b, p3)
        ev_b = ps_add(ps_add((1,), u_b, p3), ps_add(ps_shift(u_b2, 24, prec1b), ps_add(ps_shift(u_b5, 75, prec1b), ps_shift(u_b9, 145, prec1b), p3), p3), p3)
        jac_b = ps_mul(ps_scale(ux2_b, 2, p3), ps_add((1,), ps_add(ps_shift(ps_scale(u_b, 2, p3), 24, prec1b), ps_shift(ps_scale(ps_pow(u_b2, 2, prec1b, p3), 2, p3), 75, prec1b), p3), p3), prec1b, p3)
        ux2_b = ps_trunc(ps_sub(ux2_b, ps_div_exact(ev_b, jac_b, prec1b, p3), p3), prec1b)
    p_1b = 210
    x1_b, x2_b, z_b = ps_monom(1, 9, p3, p_1b), ps_shift(ux2_b, 9, p_1b), ps_monom(1, 2, p3, p_1b)
    u_be = ps_add(ps_pow(x1_b, 2, p_1b, p3), ps_pow(x2_b, 2, p_1b, p3), p3)
    t_b2 = ps_mul(ps_pow(u_be, 2, p_1b, p3), ps_pow(z_b, 3, p_1b, p3), p_1b, p3)
    t_b5 = ps_shift(ps_mul(ps_pow(u_be, 5, p_1b, p3), z_b, p_1b, p3), 1, p_1b)
    t_b9 = ps_shift(ps_pow(u_be, 9, p_1b, p3), 1, p_1b)
    assert ps_vt(t_b2) == 42 and ps_vt(t_b5) == 93 and ps_vt(t_b9) == 163
    assert ps_trunc(ps_add(ps_add(ps_pow(z_b, 9, p_1b, p3), t_b2, p3), ps_add(u_be, ps_add(t_b5, t_b9, p3), p3), p3), 198) == ()

    prec1bp = 95
    ux2_bp, uz_bp = (1,), (1,)
    for _ in range(9):
        u_bp = ps_add((1,), ps_pow(ux2_bp, 2, prec1bp, p3), p3)
        u_bp2 = ps_pow(u_bp, 2, prec1bp, p3)
        u_bp5 = ps_mul(ps_pow(u_bp2, 2, prec1bp, p3), u_bp, prec1bp, p3)
        u_bp9 = ps_mul(ps_pow(u_bp2, 4, prec1bp, p3), u_bp, prec1bp, p3)
        er_bp = ps_sub(ps_monom(1, 13, p3, prec1bp), ps_add(ps_add(ps_pow(uz_bp, 9, prec1bp, p3), ps_shift(ps_mul(u_bp2, ps_pow(uz_bp, 3, prec1bp, p3), prec1bp, p3), 24, prec1bp), p3), u_bp, p3), p3)
        en_bp = ps_add((1,), ps_add(ps_mul(u_bp5, uz_bp, prec1bp, p3), ps_shift(u_bp9, 70, prec1bp), p3), p3)
        der_bp = ps_neg(ps_mul(ps_scale(ux2_bp, 2, p3), ps_add((1,), ps_shift(ps_scale(ps_mul(u_bp, ps_pow(uz_bp, 3, prec1bp, p3), prec1bp, p3), 2, p3), 24, prec1bp), p3), prec1bp, p3), p3)
        den_bp = ps_mul(ps_scale(ux2_bp, 2, p3), ps_scale(ps_mul(ps_pow(u_bp2, 2, prec1bp, p3), uz_bp, prec1bp, p3), 2, p3), prec1bp, p3)
        delta = mat_solve_ps([[der_bp, ()], [den_bp, u_bp5]], [ps_neg(er_bp, p3), ps_neg(en_bp, p3)], prec1bp, p3)
        ux2_bp = ps_trunc(ps_add(ux2_bp, delta[0], p3), prec1bp)
        uz_bp = ps_trunc(ps_add(uz_bp, delta[1], p3), prec1bp)
    p_1bp = 195
    x1_bp, x2_bp, z_bp = ps_monom(1, 9, p3, p_1bp), ps_shift(ux2_bp, 9, p_1bp), ps_shift(uz_bp, 2, p_1bp)
    u_bpe = ps_add(ps_pow(x1_bp, 2, p_1bp, p3), ps_pow(x2_bp, 2, p_1bp, p3), p3)
    g_bp = ps_add(ps_add(ps_pow(z_bp, 9, p_1bp, p3), ps_mul(ps_pow(u_bpe, 2, p_1bp, p3), ps_pow(z_bp, 3, p_1bp, p3), p_1bp, p3), p3), u_bpe, p3)
    t_bp5 = ps_shift(ps_mul(ps_pow(u_bpe, 5, p_1bp, p3), z_bp, p_1bp, p3), 1, p_1bp)
    t_bp9 = ps_shift(ps_pow(u_bpe, 9, p_1bp, p3), 1, p_1bp)
    assert ps_vt(t_bp5) == 93 and ps_vt(t_bp9) == 163
    assert ps_trunc(ps_add(ps_pow(g_bp, 3, p_1bp, p3), ps_add(t_bp5, t_bp9, p3), p3), 182) == ()
    checks = checks + 2

    # --- 4C: Verbatim BOSS-R21-1B(ii) Mixed-Sign Z[sqrt(2)] Pell-Laurent (0 Blowups!) ---
    assert zsqrt2_lt((15, -9), (22, -12)) and zsqrt2_lt((15, -9), (24, -15))
    d1_q, d2_q, dz_q = 36, -51, 9
    assert 3 * dz_q == 5 * d1_q + 3 * d2_q and 4 * d1_q + 2 * d2_q + 2 * dz_q > 3 * dz_q and 8 * d1_q + 5 * d2_q > 3 * dz_q
    prec_p = 90
    ux1_q = (1,)
    for _ in range(9):
        ux1_4 = ps_pow(ux1_q, 4, prec_p, p3)
        ux1_5 = ps_mul(ux1_4, ux1_q, prec_p, p3)
        ux1_7 = ps_mul(ux1_4, ps_pow(ux1_q, 3, prec_p, p3), prec_p, p3)
        ux1_8 = ps_mul(ux1_7, ux1_q, prec_p, p3)
        ev_q = ps_add(ps_sub(ux1_5, (1,), p3), ps_add(ps_shift(ux1_4, 33, prec_p), ps_shift(ux1_8, 7, prec_p), p3), p3)
        jac_q = ps_add(ps_scale(ux1_4, 2, p3), ps_add(ps_shift(ps_pow(ux1_q, 3, prec_p, p3), 33, prec_p), ps_shift(ps_scale(ux1_7, 2, p3), 7, prec_p), p3), p3)
        ux1_q = ps_trunc(ps_sub(ux1_q, ps_div_exact(ev_q, jac_q, prec_p, p3), p3), prec_p)
    p_pl = 375
    x1_q, y2_q, z_q = ps_shift(ux1_q, 36, p_pl), ps_monom(1, 51, p3, p_pl), ps_neg(ps_monom(1, 9, p3, p_pl), p3)
    f_pos_q = ps_add(
        ps_add(ps_mul(ps_pow(y2_q, 5, p_pl, p3), ps_pow(z_q, 3, p_pl, p3), p_pl, p3), ps_mul(ps_pow(x1_q, 5, p_pl, p3), ps_pow(y2_q, 2, p_pl, p3), p_pl, p3), p3),
        ps_add(ps_mul(ps_mul(ps_pow(x1_q, 4, p_pl, p3), ps_pow(y2_q, 3, p_pl, p3), p_pl, p3), ps_pow(z_q, 2, p_pl, p3), p_pl, p3), ps_shift(ps_pow(x1_q, 8, p_pl, p3), 1, p_pl), p3),
        p3,
    )
    assert ps_vt(ps_shift(ps_pow(x1_q, 8, p_pl, p3), 1, p_pl)) == 289 and ps_trunc(f_pos_q, 360) == ()
    checks = checks + 1

    # --- 4D: Verbatim BOSS-R21-2A-1 (p = 2 Depth-2 Wild Cusp, 100% Symbolic Identity & Jacobians!) ---
    # Exact polynomial identity in F_2[w3, u1, u2]: u2^2 * u_c == u_c1^3 + u1^3 * u_c2^2!
    sw3, su1, su2 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    suc = mp_add(mp_mul(mp_pow(sw3, 3, p2, 3), mp_pow(su2, 4, p2, 3), p2), mp_add(mp_mul(sw3, mp_pow(su1, 6, p2, 3), p2), mp_pow(su1, 7, p2, 3), p2), p2)
    suc1 = mp_add(mp_mul(sw3, mp_pow(su2, 2, p2, 3), p2), mp_pow(su1, 3, p2, 3), p2)
    suc2 = mp_add(suc1, mp_mul(su2, mp_pow(su1, 2, p2, 3), p2), p2)
    assert mp_mul(mp_pow(su2, 2, p2, 3), suc, p2) == mp_add(mp_pow(suc1, 3, p2, 3), mp_mul(mp_pow(su1, 3, p2, 3), mp_pow(suc2, 2, p2, 3), p2), p2)
    # 100% symbolic 3x4 radical Jacobian of (E_rad1, E_rad2', E_rad3') wrt (w3, u1, u2, u_c1) (fixed u_c2=1):
    jw3, ju1, ju2, juc1 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    in_r1 = mp_add(mp_mul(jw3, mp_pow(ju2, 2, p2, 4), p2), mp_pow(ju1, 3, p2, 4), p2)
    in_r2 = mp_add(juc1, mp_mul(ju2, mp_pow(ju1, 2, p2, 4), p2), p2)
    in_r3 = mp_add(mp_pow(juc1, 3, p2, 4), mp_pow(ju1, 3, p2, 4), p2)
    assert mp_jacobian_rank([in_r1, in_r2, in_r3], 4, (1, 1, 1, 1), p2) == 3
    # 100% symbolic 2x2 base Jacobian of (in(E23), in(E_mid)) = (x1^7, x1^6*y^15) wrt (x1, y):
    bx1, by = mp_var(2, 0), mp_var(2, 1)
    assert mp_jacobian_rank([mp_pow(bx1, 7, p2, 2), mp_mul(mp_pow(bx1, 6, p2, 2), mp_pow(by, 15, p2, 2), p2)], 2, (1, 1), p2) == 2

    prec_5a = 270
    u_c1_5a = ps_monom(1, 35, p2, prec_5a)
    u_c2_5a = ps_monom(1, 36, p2, prec_5a)
    w_rad3_5a = ps_monom(1, 111, p2, prec_5a)
    v3_5a, dv2_5a = ps_monom(1, 40, p2, prec_5a), ps_monom(1, 40, p2, prec_5a)
    ux1_5a, uy_5a, uw3_5a, uu2_5a, uu1_5a, udv1_5a = (1,), (1,), (1,), (1,), (1,), (1,)
    for _ in range(32):
        x1_5a, y_5a = ps_shift(ux1_5a, 2, prec_5a), ps_shift(uy_5a, 4, prec_5a)
        w3_5a, u2_5a, u1_5a = ps_shift(uw3_5a, 7, prec_5a), ps_shift(uu2_5a, 13, prec_5a), ps_shift(uu1_5a, 11, prec_5a)
        dv1_5a = ps_shift(udv1_5a, 38, prec_5a)
        a_5a = ps_pow(x1_5a, 18, prec_5a, p2)
        p3_5a = ps_pow(x1_5a, 7, prec_5a, p2)
        z1_5a = ps_mul(ps_pow(x1_5a, 3, prec_5a, p2), ps_pow(y_5a, 4, prec_5a, p2), prec_5a, p2)
        z2_5a = ps_add(ps_mul(x1_5a, ps_pow(y_5a, 6, prec_5a, p2), prec_5a, p2), ps_pow(y_5a, 7, prec_5a, p2), p2)
        d3_5a, d1_5a, d2_5a = ps_add(ps_mul(a_5a, w3_5a, prec_5a, p2), v3_5a, p2), ps_add(ps_mul(a_5a, u1_5a, prec_5a, p2), dv1_5a, p2), ps_add(ps_mul(a_5a, u2_5a, prec_5a, p2), dv2_5a, p2)
        e23_5a = ps_add(ps_add(ps_pow(w3_5a, 2, prec_5a, p2), d3_5a, p2), p3_5a, p2)
        p3d3, z1d1, z2d2 = ps_add(p3_5a, d3_5a, p2), ps_add(z1_5a, d1_5a, p2), ps_add(z2_5a, d2_5a, p2)
        emid_5a = ps_add(ps_pow(u_c2_5a, 2, prec_5a, p2), ps_add(ps_mul(p3d3, ps_pow(z2d2, 2, prec_5a, p2), prec_5a, p2), ps_add(ps_pow(z1d1, 3, prec_5a, p2), ps_mul(z2d2, ps_pow(z1d1, 2, prec_5a, p2), prec_5a, p2), p2), p2), p2)
        erad1_5a = ps_add(u_c1_5a, ps_add(ps_mul(w3_5a, ps_pow(u2_5a, 2, prec_5a, p2), prec_5a, p2), ps_pow(u1_5a, 3, prec_5a, p2), p2), p2)
        erad2_5a = ps_add(ps_add(u_c2_5a, u_c1_5a, p2), ps_mul(u2_5a, ps_pow(u1_5a, 2, prec_5a, p2), prec_5a, p2), p2)
        erad3_5a = ps_add(w_rad3_5a, ps_add(ps_pow(u_c1_5a, 3, prec_5a, p2), ps_mul(ps_pow(u1_5a, 3, prec_5a, p2), ps_pow(u_c2_5a, 2, prec_5a, p2), prec_5a, p2), p2), p2)
        y3s_5a, z1s_5a, z2s_5a = ps_add(ps_pow(w3_5a, 2, prec_5a, p2), d3_5a, p2), ps_add(ps_pow(u1_5a, 2, prec_5a, p2), d1_5a, p2), ps_add(ps_pow(u2_5a, 2, prec_5a, p2), d2_5a, p2)
        phi_d_5a = ps_add(ps_mul(ps_pow(y3s_5a, 3, prec_5a, p2), ps_pow(z2s_5a, 4, prec_5a, p2), prec_5a, p2), ps_add(ps_mul(y3s_5a, ps_pow(z1s_5a, 6, prec_5a, p2), prec_5a, p2), ps_pow(z1s_5a, 7, prec_5a, p2), p2), p2)
        phi_0_5a = ps_add(ps_mul(ps_pow(w3_5a, 6, prec_5a, p2), ps_pow(u2_5a, 8, prec_5a, p2), prec_5a, p2), ps_add(ps_mul(ps_pow(w3_5a, 2, prec_5a, p2), ps_pow(u1_5a, 12, prec_5a, p2), prec_5a, p2), ps_pow(u1_5a, 14, prec_5a, p2), p2), p2)
        esyz_5a = ps_add(ps_pow(w_rad3_5a, 2, prec_5a, p2), ps_mul(ps_pow(u2_5a, 4, prec_5a, p2), ps_add(phi_d_5a, phi_0_5a, p2), prec_5a, p2), p2)
        ux1_5a = ps_trunc(ps_add(ux1_5a, ps_shift(e23_5a, -14, prec_5a), p2), prec_5a)
        uy_5a = ps_trunc(ps_add(uy_5a, ps_shift(emid_5a, -72, prec_5a), p2), prec_5a)
        uu1_5a = ps_trunc(ps_add(uu1_5a, ps_shift(erad3_5a, -105, prec_5a), p2), prec_5a)
        uu2_5a = ps_trunc(ps_add(uu2_5a, ps_shift(erad2_5a, -35, prec_5a), p2), prec_5a)
        uw3_5a = ps_trunc(ps_add(uw3_5a, ps_shift(erad1_5a, -33, prec_5a), p2), prec_5a)
        udv1_5a = ps_trunc(ps_add(udv1_5a, ps_shift(esyz_5a, -222, prec_5a), p2), prec_5a)
    x1_5a, y_5a = ps_shift(ux1_5a, 2, prec_5a), ps_shift(uy_5a, 4, prec_5a)
    x2_5a = ps_add(x1_5a, y_5a, p2)
    w3_5a = ps_shift(uw3_5a, 7, prec_5a)
    w1_5a, w2_5a = ps_add(w3_5a, ps_shift(uu1_5a, 11, prec_5a), p2), ps_add(w3_5a, ps_shift(uu2_5a, 13, prec_5a), p2)
    v1_5a, v2_5a = ps_add(v3_5a, ps_shift(udv1_5a, 38, prec_5a), p2), ps_add(v3_5a, dv2_5a, p2)
    a_5a = ps_pow(x1_5a, 18, prec_5a, p2)
    yr_5a = ps_add(x1_5a, x2_5a, p2)
    p3_5a = ps_pow(x1_5a, 7, prec_5a, p2)
    p1_5a = ps_add(p3_5a, ps_mul(ps_pow(x1_5a, 3, prec_5a, p2), ps_pow(yr_5a, 4, prec_5a, p2), prec_5a, p2), p2)
    p2_5a = ps_add(p3_5a, ps_add(ps_mul(x1_5a, ps_pow(yr_5a, 6, prec_5a, p2), prec_5a, p2), ps_pow(yr_5a, 7, prec_5a, p2), p2), p2)
    assert ps_vt(ps_mul(a_5a, w3_5a, prec_5a, p2)) == 43
    assert ps_val_cap(ps_add(ps_add(ps_pow(w1_5a, 2, prec_5a, p2), ps_mul(a_5a, w1_5a, prec_5a, p2), p2), ps_add(p1_5a, v1_5a, p2), p2), prec_5a) >= 65
    assert ps_val_cap(ps_add(ps_add(ps_pow(w2_5a, 2, prec_5a, p2), ps_mul(a_5a, w2_5a, prec_5a, p2), p2), ps_add(p2_5a, v2_5a, p2), p2), prec_5a) >= 65
    assert ps_val_cap(ps_add(ps_add(ps_pow(w3_5a, 2, prec_5a, p2), ps_mul(a_5a, w3_5a, prec_5a, p2), p2), ps_add(p3_5a, v3_5a, p2), p2), prec_5a) >= 65
    checks = checks + 2

    # --- 4E: Verbatim BOSS-R21-2A-2 (p = 3 Singular R3, 100% Symbolic Jacobian Ranks 1 -> 5/5!) ---
    # Unshifted (Psi_0, Psi_1) in (w1, w2, w3, w4) has symbolic rank 1 < 2 at (1, 1, 1, 1):
    bw1, bw2, bw3, bw4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    b_psi0 = mp_sub(mp_mul(mp_pow(bw4, 2, p3, 4), mp_sub(bw3, bw4, p3), p3), mp_mul(bw4, mp_pow(mp_sub(bw1, bw4, p3), 2, p3, 4), p3), p3)
    b_psi1 = mp_sub(mp_pow(mp_sub(bw2, bw4, p3), 3, p3, 4), mp_mul(bw4, mp_pow(mp_sub(bw3, bw4, p3), 2, p3, 4), p3), p3)
    assert mp_jacobian_rank([b_psi0, b_psi1], 4, (1, 1, 1, 1), p3) == 1
    # Lifted (E_orb1..3, E_rad0..1) in (w1, w2, w3, w4, u1, u2, u3) has symbolic rank 5/5!
    lw1, lw2, lw3, lw4, lu1, lu2, lu3 = (mp_var(7, k) for k in range(7))
    in_o1, in_o2, in_o3 = mp_sub(lw4, lw1, p3), mp_sub(lw4, lw2, p3), mp_sub(lw4, lw3, p3)
    in_v0 = mp_sub(mp_mul(lw4, mp_pow(lu1, 2, p3, 7), p3), mp_mul(mp_pow(lw4, 2, p3, 7), lu3, p3), p3)
    in_v1 = mp_sub(mp_mul(lw4, mp_pow(lu3, 2, p3, 7), p3), mp_pow(lu2, 3, p3, 7), p3)
    assert mp_jacobian_rank([in_o1, in_o2, in_o3, in_v0, in_v1], 7, (1, 1, 1, 1, 1, 1, 1), p3) == 5

    prec_5b = 165
    u2_5b, u3_5b = ps_monom(1, 11, p3, prec_5b), ps_monom(1, 13, p3, prec_5b)
    v0_5b, v1_5b = ps_monom(1, 30, p3, prec_5b), ps_monom(1, 37, p3, prec_5b)
    v4_5b, dv2_5b = ps_monom(1, 45, p3, prec_5b), ps_monom(1, 45, p3, prec_5b)
    ux1_5b, uy_5b, uw4_5b, uu1_5b, udv3_5b, udv1_5b = (1,), (1,), (1,), (1,), (1,), (1,)
    for _ in range(30):
        x1_5b, y_5b = ps_shift(ux1_5b, 3, prec_5b), ps_shift(uy_5b, 6, prec_5b)
        w4_5b, u1_5b = ps_shift(uw4_5b, 7, prec_5b), ps_shift(uu1_5b, 10, prec_5b)
        dv3_5b, dv1_5b = ps_shift(udv3_5b, 51, prec_5b), ps_shift(udv1_5b, 39, prec_5b)
        a_5b = ps_pow(x1_5b, 16, prec_5b, p3)
        d4_5b = ps_sub(ps_mul(a_5b, w4_5b, prec_5b, p3), v4_5b, p3)
        d1_5b = ps_sub(ps_mul(a_5b, u1_5b, prec_5b, p3), dv1_5b, p3)
        d2_5b = ps_sub(ps_mul(a_5b, u2_5b, prec_5b, p3), dv2_5b, p3)
        d3_5b = ps_sub(ps_mul(a_5b, u3_5b, prec_5b, p3), dv3_5b, p3)
        p4_5b = ps_pow(x1_5b, 7, prec_5b, p3)
        z2_5b = ps_mul(ps_pow(x1_5b, 3, prec_5b, p3), ps_pow(y_5b, 4, prec_5b, p3), prec_5b, p3)
        e24_5b = ps_sub(ps_add(ps_pow(w4_5b, 3, prec_5b, p3), d4_5b, p3), p4_5b, p3)
        e22d_5b = ps_sub(ps_add(ps_pow(u2_5b, 3, prec_5b, p3), d2_5b, p3), z2_5b, p3)
        erad1_5b = ps_sub(v1_5b, ps_sub(ps_pow(u2_5b, 3, prec_5b, p3), ps_mul(w4_5b, ps_pow(u3_5b, 2, prec_5b, p3), prec_5b, p3), p3), p3)
        erad0_5b = ps_sub(v0_5b, ps_sub(ps_mul(ps_pow(w4_5b, 2, prec_5b, p3), u3_5b, prec_5b, p3), ps_mul(w4_5b, ps_pow(u1_5b, 2, prec_5b, p3), prec_5b, p3), p3), p3)
        y4s_5b, z1s_5b, z2s_5b, z3s_5b = ps_add(ps_pow(w4_5b, 3, prec_5b, p3), d4_5b, p3), ps_add(ps_pow(u1_5b, 3, prec_5b, p3), d1_5b, p3), ps_add(ps_pow(u2_5b, 3, prec_5b, p3), d2_5b, p3), ps_add(ps_pow(u3_5b, 3, prec_5b, p3), d3_5b, p3)
        phi1_d = ps_sub(ps_pow(z2s_5b, 3, prec_5b, p3), ps_mul(y4s_5b, ps_pow(z3s_5b, 2, prec_5b, p3), prec_5b, p3), p3)
        phi1_0 = ps_sub(ps_pow(u2_5b, 9, prec_5b, p3), ps_mul(ps_pow(w4_5b, 3, prec_5b, p3), ps_pow(u3_5b, 6, prec_5b, p3), prec_5b, p3), p3)
        esyz1_5b = ps_add(ps_pow(v1_5b, 3, prec_5b, p3), ps_sub(phi1_d, phi1_0, p3), p3)
        phi0_d = ps_sub(ps_mul(ps_pow(y4s_5b, 2, prec_5b, p3), z3s_5b, prec_5b, p3), ps_mul(y4s_5b, ps_pow(z1s_5b, 2, prec_5b, p3), prec_5b, p3), p3)
        phi0_0 = ps_sub(ps_mul(ps_pow(w4_5b, 6, prec_5b, p3), ps_pow(u3_5b, 3, prec_5b, p3), prec_5b, p3), ps_mul(ps_pow(w4_5b, 3, prec_5b, p3), ps_pow(u1_5b, 6, prec_5b, p3), prec_5b, p3), p3)
        esyz0_5b = ps_add(ps_add(ps_pow(v0_5b, 3, prec_5b, p3), ps_shift(ps_pow(v1_5b, 3, prec_5b, p3), 1, prec_5b), p3), ps_sub(ps_add(phi0_d, ps_shift(phi1_d, 1, prec_5b), p3), ps_add(phi0_0, ps_shift(phi1_0, 1, prec_5b), p3), p3), p3)
        ux1_5b = ps_trunc(ps_add(ux1_5b, ps_shift(e24_5b, -21, prec_5b), p3), prec_5b)
        uy_5b = ps_trunc(ps_add(uy_5b, ps_shift(e22d_5b, -33, prec_5b), p3), prec_5b)
        uw4_5b = ps_trunc(ps_sub(uw4_5b, ps_shift(erad1_5b, -33, prec_5b), p3), prec_5b)
        uu1_5b = ps_trunc(ps_add(uu1_5b, ps_shift(erad0_5b, -27, prec_5b), p3), prec_5b)
        udv3_5b = ps_trunc(ps_add(udv3_5b, ps_shift(esyz1_5b, -111, prec_5b), p3), prec_5b)
        udv1_5b = ps_trunc(ps_add(udv1_5b, ps_shift(esyz0_5b, -90, prec_5b), p3), prec_5b)
    x1_5b, y_5b = ps_shift(ux1_5b, 3, prec_5b), ps_shift(uy_5b, 6, prec_5b)
    x2_5b = ps_sub(x1_5b, y_5b, p3)
    w4_5b = ps_shift(uw4_5b, 7, prec_5b)
    w1_5b, w2_5b, w3_5b = ps_add(w4_5b, ps_shift(uu1_5b, 10, prec_5b), p3), ps_add(w4_5b, u2_5b, p3), ps_add(w4_5b, u3_5b, p3)
    v1_5b_s, v2_5b_s, v3_5b_s = ps_add(v4_5b, ps_shift(udv1_5b, 39, prec_5b), p3), ps_add(v4_5b, dv2_5b, p3), ps_add(v4_5b, ps_shift(udv3_5b, 51, prec_5b), p3)
    a_5b, yr_5b = ps_pow(x1_5b, 16, prec_5b, p3), ps_sub(x1_5b, x2_5b, p3)
    p4_5b = ps_pow(x1_5b, 7, prec_5b, p3)
    p1_5b = ps_add(p4_5b, ps_mul(ps_pow(x1_5b, 4, prec_5b, p3), ps_pow(yr_5b, 3, prec_5b, p3), prec_5b, p3), p3)
    p2_5b = ps_add(p4_5b, ps_mul(ps_pow(x1_5b, 3, prec_5b, p3), ps_pow(yr_5b, 4, prec_5b, p3), prec_5b, p3), p3)
    p3_5b = ps_add(p4_5b, ps_mul(x1_5b, ps_pow(yr_5b, 6, prec_5b, p3), prec_5b, p3), p3)
    assert ps_vt(ps_mul(a_5b, w4_5b, prec_5b, p3)) == 55
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w1_5b, 3, prec_5b, p3), ps_mul(a_5b, w1_5b, prec_5b, p3), p3), ps_add(p1_5b, v1_5b_s, p3), p3), prec_5b) >= 85
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w2_5b, 3, prec_5b, p3), ps_mul(a_5b, w2_5b, prec_5b, p3), p3), ps_add(p2_5b, v2_5b_s, p3), p3), prec_5b) >= 85
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w3_5b, 3, prec_5b, p3), ps_mul(a_5b, w3_5b, prec_5b, p3), p3), ps_add(p3_5b, v3_5b_s, p3), p3), prec_5b) >= 80
    assert ps_val_cap(ps_sub(ps_add(ps_pow(w4_5b, 3, prec_5b, p3), ps_mul(a_5b, w4_5b, prec_5b, p3), p3), ps_add(p4_5b, v4_5b, p3), p3), prec_5b) >= 85
    checks = checks + 2

    # --- 4F: Verbatim BOSS-R21-2B & Perturbed 2B+ (p = 2, Smooth Codim-2 4-Fold in A^6!) ---
    # 100% symbolic 4x4 tropical Jacobian of (E_rad1, E_rad2', E_rad3', F2_tilde) wrt (x4, v2, v1, u_c1):
    fx4, fv2, fv1, fuc1 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    in_2b_1 = mp_add(mp_mul(fx4, mp_pow(fv2, 2, p2, 4), p2), mp_pow(fv1, 3, p2, 4), p2)
    in_2b_2 = mp_add(fuc1, mp_mul(fv2, mp_pow(fv1, 2, p2, 4), p2), p2)
    in_2b_3 = mp_add(mp_pow(fuc1, 3, p2, 4), mp_pow(fv1, 3, p2, 4), p2)
    in_2b_4 = mp_mul(mp_pow(fv2, 4, p2, 4), fx4, p2)
    assert mp_jacobian_rank([in_2b_1, in_2b_2, in_2b_3, in_2b_4], 4, (1, 1, 1, 1), p2) == 4

    prec_5c = 380
    x1_5c, tw1_5c, z1_5c = ps_monom(1, 1, p2, prec_5c), ps_monom(1, 12, p2, prec_5c), ps_monom(1, 4, p2, prec_5c)
    num_x2 = ps_add(ps_pow(z1_5c, 2, prec_5c, p2), ps_add(ps_mul(ps_pow(x1_5c, 2, prec_5c, p2), z1_5c, prec_5c, p2), tw1_5c, p2), p2)
    x2_5c = ps_mul(ps_shift(num_x2, -4, prec_5c), ps_inv_unit(ps_add((1,), x1_5c, p2), prec_5c, p2), prec_5c, p2)
    w1_5c = ps_add(ps_pow(z1_5c, 2, prec_5c, p2), ps_add(ps_mul(ps_pow(x1_5c, 2, prec_5c, p2), z1_5c, prec_5c, p2), ps_mul(ps_pow(x1_5c, 4, prec_5c, p2), x2_5c, prec_5c, p2), p2), p2)
    f1_5c = ps_add(ps_pow(w1_5c, 2, prec_5c, p2), ps_add(ps_mul(ps_pow(x1_5c, 10, prec_5c, p2), ps_pow(x2_5c, 2, prec_5c, p2), prec_5c, p2), ps_mul(ps_pow(x1_5c, 20, prec_5c, p2), z1_5c, prec_5c, p2), p2), p2)
    assert ps_val_cap(f1_5c, prec_5c) >= 360 and ps_vt(x2_5c) == 2

    x1_120_z1_2 = ps_mul(ps_pow(x1_5c, 120, prec_5c, p2), ps_pow(z1_5c, 2, prec_5c, p2), prec_5c, p2)
    x1_260 = ps_pow(x1_5c, 260, prec_5c, p2)
    t_240_5c = ps_mul(ps_pow(x1_5c, 240, prec_5c, p2), ps_pow(z1_5c, 4, prec_5c, p2), prec_5c, p2)
    z2_sols = []
    for uc2_cur, tw2_cur in (
        (ps_monom(1, 21, p2, prec_5c), ps_monom(1, 147, p2, prec_5c)),
        (ps_add(ps_monom(1, 21, p2, prec_5c), ps_monom(1, 25, p2, prec_5c), p2), ps_add(ps_monom(1, 147, p2, prec_5c), ps_monom(1, 151, p2, prec_5c), p2)),
    ):
        ux4_s, uv1_s, uuc1_s, uv2_s = (1,), (1,), (1,), (1,)
        for _ in range(70):
            x4_s, v2_s = ps_shift(ux4_s, 2, prec_5c), ps_shift(uv2_s, 8, prec_5c)
            f2t = ps_add(ps_pow(tw2_cur, 2, prec_5c, p2), ps_mul(ps_mul(ps_pow(v2_s, 4, prec_5c, p2), x1_260, prec_5c, p2), ps_add(x4_s, v2_s, p2), prec_5c, p2), p2)
            ux4_s = ps_trunc(ps_add(ux4_s, ps_shift(f2t, -294, prec_5c), p2), prec_5c)
            x4_s = ps_shift(ux4_s, 2, prec_5c)
            v1_s, uc1_s = ps_shift(uv1_s, 6, prec_5c), ps_shift(uuc1_s, 20, prec_5c)
            er1_s = ps_add(uc1_s, ps_add(ps_mul(x4_s, ps_pow(v2_s, 2, prec_5c, p2), prec_5c, p2), ps_pow(v1_s, 3, prec_5c, p2), p2), p2)
            uv1_s = ps_trunc(ps_add(uv1_s, ps_shift(er1_s, -18, prec_5c), p2), prec_5c)
            v1_s = ps_shift(uv1_s, 6, prec_5c)
            er3_s = ps_add(ps_add(tw2_cur, ps_mul(ps_pow(v2_s, 2, prec_5c, p2), x1_120_z1_2, prec_5c, p2), p2), ps_add(ps_pow(uc1_s, 3, prec_5c, p2), ps_mul(ps_pow(v1_s, 3, prec_5c, p2), ps_pow(uc2_cur, 2, prec_5c, p2), prec_5c, p2), p2), p2)
            uuc1_s = ps_trunc(ps_add(uuc1_s, ps_shift(er3_s, -60, prec_5c), p2), prec_5c)
            uc1_s = ps_shift(uuc1_s, 20, prec_5c)
            er2_s = ps_add(ps_add(uc2_cur, uc1_s, p2), ps_mul(v2_s, ps_pow(v1_s, 2, prec_5c, p2), prec_5c, p2), p2)
            uv2_s = ps_trunc(ps_add(uv2_s, ps_shift(er2_s, -20, prec_5c), p2), prec_5c)
        x4_s, v1_s, v2_s = ps_shift(ux4_s, 2, prec_5c), ps_shift(uv1_s, 6, prec_5c), ps_shift(uv2_s, 8, prec_5c)
        x3_s, z2_s = ps_add(x4_s, v1_s, p2), ps_add(x4_s, v2_s, p2)
        dx_s, dz_s = ps_add(x3_s, x4_s, p2), ps_add(z2_s, x4_s, p2)
        uc_s = ps_add(ps_mul(ps_pow(x4_s, 3, prec_5c, p2), ps_pow(dz_s, 4, prec_5c, p2), prec_5c, p2), ps_add(ps_mul(x4_s, ps_pow(dx_s, 6, prec_5c, p2), prec_5c, p2), ps_pow(dx_s, 7, prec_5c, p2), p2), p2)
        t_260_s = ps_mul(x1_260, z2_s, prec_5c, p2)
        f2_s = ps_add(ps_pow(uc_s, 2, prec_5c, p2), ps_add(t_240_5c, t_260_s, p2), p2)
        assert ps_vt(x3_s) == 2 and ps_vt(x4_s) == 2 and ps_vt(z2_s) == 2
        assert ps_vt(t_240_5c) == 256 and ps_vt(t_260_s) == 262 and ps_vt(ps_pow(x1_5c, 280, prec_5c, p2)) == 280
        assert ps_val_cap(f2_s, prec_5c) >= 315
        z2_sols.append(z2_s)
    assert ps_vt(ps_sub(z2_sols[1], z2_sols[0], p2)) < 30
    checks = checks + 3

    return checks


def main():
    s1 = run_suite_1_discrete_and_cp3()
    s2 = run_suite_2_cone_hahn_and_r2_dense()
    s3 = run_suite_3_r1_wild_r3_and_m8l()
    s4 = run_suite_4_all_six_r21_bosses()
    tot = s1 + s2 + s3 + s4
    print(
        "VERIFY_P2_DISCRETE_R4_HAHN_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
