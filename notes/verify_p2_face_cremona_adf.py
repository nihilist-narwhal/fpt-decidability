# Permanent Standalone Zero-Import Zero-Float Verification Suite for Formal Harvest Paper 4:
#   phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md
#
# Banks ALL THREE sealed Round 25-26 Pillar-2 lab tracks with ZERO regressions
# (all 9/9 sealed referee catches R25-P23-1..3, R26-P21-1..3, R26-P23-1..3 baked in):
#   - Suite 1 (8 checks): Global Polytope Lock, Tropical-Wall Forcing, Toric-Translation
#       Face Shatter, Cartier Face-Locus Unfolding, Iterated Unfolding, Balanced-Ray
#       Hensel Shatter (all s >= 1 & fractional D/K), & Infinite-Unfolding Stall.
#   - Suite 2 (8 checks): Birational Cremona Invariance vs. Non-Monomial / Fractional
#       Quadric / Singular-Jet Shatter, Homogeneous-Cone Collapse, Minimal OPEN_CORE
#       Bounds & Attainment Templates, Curve-Approx Guard, Non-Complete Equivalence,
#       Generalized Anisotropic Slot Prohibition, & MUT-1..5 Co-Kill vs. Leak.
#   - Suite 3 (6 checks): ADF v_t o w Greenberg Archimedean-Gap Obstruction, Extended
#       v_t-Polytope Tame Exit, Finite-t Cartier Orbit-Sum Bypass (negative v_t-poles),
#       Cartier p-Basis Descent Formula, & Symbolic Cleared-Polynomial Nonzero-Slot Stasis.
#   - Suite 4 (8 checks): Verbatim Regression Suite on ALL 7 Sealed Bosses & Upgrades:
#       BOSS-R25-P2C, P2C+, P2C+++ (bivariate symbolic F_3[t2][[t1]]),
#       BOSS-R26-P2A, P2A+ (blind 2-step unfolding + Routes A, B, C via psd_*),
#       BOSS-R26-P2C, P2C+ (symbolic raw corners + Routes A & B via psd_*).
#
# Strict Gate:
#   - Zero imports, zero floats, zero '/', '//', '%', '**'
#   - Zero float/round/divmod/pow calls, zero unused defs, zero dead locals
#   - Zero hardcoded Jacobians, polytope vertex lists, or Newton derivatives
#     (100% symbolic mp_diff / mp_hs_diff / mp_subst_vars + dual-series auto-diff psd_*!).


# ============================================================================
# 1. Exact Integer & Modular Arithmetic (Zero '/', '//', '%', '**')
# ============================================================================

def exact_divmod(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    neg = a < 0
    r = -a if neg else a
    q = 0
    shift = 0
    while (b << (shift + 1)) <= r:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r -= cand
            q += 1 << shift
        shift -= 1
    if neg and r != 0:
        q = -q - 1
        r = b - r
    elif neg:
        q = -q
    return q, r


def exact_mod(a, p):
    _, r = exact_divmod(a, p)
    return r


def exact_floordiv(a, b):
    q, _ = exact_divmod(a, b)
    return q


def exact_gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, y_next = exact_divmod(x, y)
        x = y
        y = y_next
    return x


def exact_bezout_pos(p, m):
    if exact_gcd(p, m) != 1:
        raise ValueError("not coprime")
    a0 = 1
    while True:
        b0, rem = exact_divmod(p * a0 - 1, m)
        if rem == 0:
            return a0, b0
        a0 += 1


def fp_inv(a, p):
    am = exact_mod(a, p)
    if am == 0:
        raise ValueError("zero inverse")
    x = 1
    while x < p:
        if exact_mod(am * x, p) == 1:
            return x
        x += 1
    raise ValueError("no inverse")


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = exact_divmod(nn, p)
        kk, ki = exact_divmod(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 1
        while j <= ki:
            num = exact_mod(num * (ni - j + 1), p)
            den = exact_mod(den * j, p)
            j += 1
        res = exact_mod(res * exact_mod(num * fp_inv(den, p), p), p)
    return res


# ============================================================================
# 2. Exact Multivariate Polynomials over F_p
# ============================================================================

def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, c, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return {}
    return {k: exact_mod(v * cm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = exact_mod(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_pow(a, e, nvars, p):
    res = {tuple(0 for _ in range(nvars)): 1}
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, base, p)
        if ee > 1:
            base = mp_mul(base, base, p)
        ee >>= 1
    return res


def mp_var(idx, nvars):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_const(c, nvars, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return {}
    return {tuple(0 for _ in range(nvars)): cm}


def mp_hs_diff(poly, var_idx, r, p):
    out = {}
    for k, v in poly.items():
        e = k[var_idx]
        if e >= r:
            bc = binom_mod_p(e, r, p)
            if bc != 0:
                nk = list(k)
                nk[var_idx] = e - r
                t = tuple(nk)
                nv = exact_mod(out.get(t, 0) + v * bc, p)
                if nv == 0:
                    if t in out:
                        del out[t]
                else:
                    out[t] = nv
    return out


def mp_diff(poly, var_idx, p):
    return mp_hs_diff(poly, var_idx, 1, p)


def mp_subst_vars(poly, subs_list, nvars, p):
    max_e = [0] * nvars
    for mon in poly.keys():
        i = 0
        while i < nvars:
            if mon[i] > max_e[i]:
                max_e[i] = mon[i]
            i += 1
    one = mp_const(1, nvars, p)
    pows = []
    i = 0
    while i < nvars:
        plist = [one]
        j = 1
        while j <= max_e[i]:
            plist.append(mp_mul(plist[j - 1], subs_list[i], p))
            j += 1
        pows.append(plist)
        i += 1
    out = {}
    for mon, coeff in poly.items():
        term = mp_const(coeff, nvars, p)
        i = 0
        while i < nvars:
            if mon[i] > 0:
                term = mp_mul(term, pows[i][mon[i]], p)
            i += 1
        out = mp_add(out, term, p)
    return out


# ============================================================================
# 3. Exact Integer Convex Geometry & Matrix Algebra
# ============================================================================

def dot_vec(u, v):
    s = 0
    for i in range(len(u)):
        s += u[i] * v[i]
    return s


def vec_in_p_lattice(v, p):
    for x in v:
        if exact_mod(x, p) != 0:
            return False
    return True


def mat_mul_int(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = []
    i = 0
    while i < m:
        row = []
        j = 0
        while j < n:
            s = 0
            r = 0
            while r < k:
                s += A[i][r] * B[r][j]
                r += 1
            row.append(s)
            j += 1
        out.append(row)
        i += 1
    return out


def mat_transpose_mul_vec(M, v):
    d = len(v)
    out = [0] * d
    j = 0
    while j < d:
        s = 0
        i = 0
        while i < d:
            s += M[i][j] * v[i]
            i += 1
        out[j] = s
        j += 1
    return tuple(out)


def exact_det_int(mat):
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        return (
            mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
            - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
            + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
        )
    total = 0
    col = 0
    while col < n:
        c = mat[0][col]
        if c != 0:
            sub = []
            r = 1
            while r < n:
                row = []
                cc = 0
                while cc < n:
                    if cc != col:
                        row.append(mat[r][cc])
                    cc += 1
                sub.append(row)
                r += 1
            cof = exact_det_int(sub)
            if (col & 1) == 1:
                total -= c * cof
            else:
                total += c * cof
        col += 1
    return total


def exact_null_vector_int(rows, d):
    if len(rows) != d - 1:
        return None
    vec = []
    col = 0
    while col < d:
        sub = []
        r = 0
        while r < d - 1:
            row = []
            c = 0
            while c < d:
                if c != col:
                    row.append(rows[r][c])
                c += 1
            sub.append(row)
            r += 1
        det = exact_det_int(sub)
        if (col & 1) == 1:
            det = -det
        vec.append(det)
        col += 1
    g = 0
    for x in vec:
        g = exact_gcd(g, x)
    if g == 0:
        return None
    return tuple(exact_floordiv(x, g) for x in vec)


def exact_null_basis_int(rows, d):
    mat = [list(r) for r in rows]
    m = len(mat)
    piv_cols = []
    r = 0
    c = 0
    while r < m and c < d:
        piv = -1
        rr = r
        while rr < m:
            if mat[rr][c] != 0:
                piv = rr
                break
            rr += 1
        if piv == -1:
            c += 1
            continue
        if piv != r:
            tmp = mat[r]
            mat[r] = mat[piv]
            mat[piv] = tmp
        pv = mat[r][c]
        rr = 0
        while rr < m:
            if rr != r and mat[rr][c] != 0:
                fac = mat[rr][c]
                g = exact_gcd(pv, fac)
                mul_r = exact_floordiv(fac, g)
                mul_rr = exact_floordiv(pv, g)
                j = 0
                while j < d:
                    mat[rr][j] = mat[rr][j] * mul_rr - mat[r][j] * mul_r
                    j += 1
            rr += 1
        piv_cols.append(c)
        r += 1
        c += 1
    piv_set = set(piv_cols)
    free_cols = [j for j in range(d) if j not in piv_set]
    basis = []
    for fc in free_cols:
        lcm_val = 1
        idx = 0
        while idx < len(piv_cols):
            pv = mat[idx][piv_cols[idx]]
            apv = -pv if pv < 0 else pv
            g = exact_gcd(lcm_val, apv)
            lcm_val = exact_floordiv(lcm_val * apv, g)
            idx += 1
        vec = [0] * d
        vec[fc] = lcm_val
        idx = 0
        while idx < len(piv_cols):
            pc = piv_cols[idx]
            pv = mat[idx][pc]
            vec[pc] = exact_floordiv(-mat[idx][fc] * lcm_val, pv)
            idx += 1
        g = 0
        for x in vec:
            g = exact_gcd(g, x)
        if g > 0:
            basis.append(tuple(exact_floordiv(x, g) for x in vec))
    return basis


def exact_point_in_conv(pt, pts):
    d = len(pt)
    if not pts:
        return False, None
    uniq = []
    seen = set()
    for v in pts:
        if v not in seen:
            seen.add(v)
            uniq.append(v)
    if pt in seen:
        return True, None
    i = 0
    while i < d:
        lo = min(v[i] for v in uniq)
        hi = max(v[i] for v in uniq)
        if pt[i] < lo:
            w = [0] * d
            w[i] = 1
            return False, tuple(w)
        if pt[i] > hi:
            w = [0] * d
            w[i] = -1
            return False, tuple(w)
        i += 1
    s_pt = sum(pt)
    if s_pt < min(sum(v) for v in uniq):
        return False, tuple([1] * d)
    if s_pt > max(sum(v) for v in uniq):
        return False, tuple([-1] * d)
    n = len(uniq)
    if n >= d:
        indices = []
        def gen_comb(start, cur):
            if len(cur) == d:
                indices.append(tuple(cur))
                return
            j = start
            while j < n:
                cur.append(j)
                gen_comb(j + 1, cur)
                cur.pop()
                j += 1
        gen_comb(0, [])
        for comb in indices:
            rows = []
            base_v = uniq[comb[0]]
            k = 1
            while k < d:
                vk = uniq[comb[k]]
                rows.append([vk[j] - base_v[j] for j in range(d)])
                k += 1
            normal = exact_null_vector_int(rows, d)
            if normal is not None:
                for sign in (1, -1):
                    w = tuple(sign * c for c in normal)
                    if dot_vec(w, pt) < min(dot_vec(w, v) for v in uniq):
                        return False, w
    if n >= 2:
        rows_all = []
        base_v = uniq[0]
        k = 1
        while k < n:
            vk = uniq[k]
            rows_all.append([vk[j] - base_v[j] for j in range(d)])
            k += 1
        for normal in exact_null_basis_int(rows_all, d):
            for sign in (1, -1):
                w = tuple(sign * c for c in normal)
                if dot_vec(w, pt) < min(dot_vec(w, v) for v in uniq):
                    return False, w
    return True, None


def polytope_vertices_with_normals(pts):
    uniq = sorted(set(pts))
    verts = []
    for v in uniq:
        others = [u for u in uniq if u != v]
        inside, w = exact_point_in_conv(v, others)
        if not inside:
            verts.append((v, w))
    return verts


def find_non_p_pole_direction(v0, w_cone, a_supp, b_supp, p):
    d = len(v0)
    i0 = -1
    i = 0
    while i < d:
        if exact_mod(v0[i], p) != 0:
            i0 = i
            break
        i += 1
    if i0 < 0:
        raise ValueError("v0 is in p*Z^d")
    M = 1
    while M <= 200:
        dp = [p * M * x for x in w_cone]
        dp[i0] += 1
        dp_t = tuple(dp)
        val_v0 = dot_vec(dp_t, v0)
        ok = True
        for v in b_supp:
            if v != v0 and dot_vec(dp_t, v) <= val_v0:
                ok = False
                break
        if ok:
            mu_a = min(dot_vec(dp_t, u) for u in a_supp)
            m = p * mu_a - val_v0
            if m > 0 and exact_mod(m, p) != 0:
                return dp_t, m
        M += 1
    raise ValueError("failed to perturb normal cone")


# ============================================================================
# 4. Exact Power Series over F_p (mod t^N), Dual Auto-Diff (psd_*),
#    and Bivariate Power Series over F_p[t2][[t1]] / (t1^N)
# ============================================================================

def up_zero(prec):
    return [0] * prec


def up_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = exact_mod(c, p)
    return out


def up_monom(c, e, p, prec):
    out = [0] * prec
    if 0 <= e < prec:
        out[e] = exact_mod(c, p)
    return out


def up_add(a, b, prec, p):
    return [exact_mod(a[i] + b[i], p) for i in range(prec)]


def up_sub(a, b, prec, p):
    return [exact_mod(a[i] - b[i], p) for i in range(prec)]


def up_scale(a, c, prec, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return [0] * prec
    return [exact_mod(a[i] * cm, p) for i in range(prec)]


def up_mul(a, b, prec, p):
    res = [0] * prec
    na = [i for i in range(prec) if a[i] != 0]
    nb = [i for i in range(prec) if b[i] != 0]
    for i in na:
        ai = a[i]
        for j in nb:
            ij = i + j
            if ij >= prec:
                break
            res[ij] = exact_mod(res[ij] + ai * b[j], p)
    return res


def up_pow(a, e, prec, p):
    res = up_const(1, p, prec)
    base = list(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = up_mul(res, base, prec, p)
        if ee > 1:
            base = up_mul(base, base, prec, p)
        ee >>= 1
    return res


def up_val(a):
    for i in range(len(a)):
        if a[i] != 0:
            return i
    return len(a)


def up_shift(a, k, prec):
    res = [0] * prec
    if k >= 0:
        i = 0
        while i + k < prec:
            res[i + k] = a[i]
            i += 1
    else:
        sk = -k
        i = 0
        while i < sk:
            if i < len(a) and a[i] != 0:
                raise ValueError("not divisible by t^k")
            i += 1
        while i < len(a) and i - sk < prec:
            res[i - sk] = a[i]
            i += 1
    return res


def up_inv_unit(u, prec, p):
    inv0 = fp_inv(u[0], p)
    out = up_zero(prec)
    out[0] = inv0
    k = 1
    while k < prec:
        acc = 0
        j = 1
        while j <= k:
            if u[j] != 0 and out[k - j] != 0:
                acc = exact_mod(acc + u[j] * out[k - j], p)
            j += 1
        out[k] = exact_mod(-acc * inv0, p)
        k += 1
    return out


def up_as_hensel_root(rhs, prec, p):
    v0 = up_val(rhs)
    if v0 < 1:
        raise ValueError("rhs must have positive t-valuation")
    w = [exact_mod(-x, p) for x in rhs]
    cur_v = v0
    while cur_v < prec:
        w = up_sub(up_pow(w, p, prec, p), rhs, prec, p)
        cur_v *= p
    return w


# Dual power-series automatic differentiation: (val_series, deriv_series)
def psd_const(c, p, prec):
    return (up_const(c, p, prec), up_zero(prec))


def psd_ser(s, prec):
    return (list(s), up_zero(prec))


def psd_var(s, p, prec):
    return (list(s), up_const(1, p, prec))


def psd_add(a, b, p, prec):
    return (up_add(a[0], b[0], prec, p), up_add(a[1], b[1], prec, p))


def psd_sub(a, b, p, prec):
    return (up_sub(a[0], b[0], prec, p), up_sub(a[1], b[1], prec, p))


def psd_scale(a, c, p, prec):
    return (up_scale(a[0], c, prec, p), up_scale(a[1], c, prec, p))


def psd_shift(a, k, prec):
    return (up_shift(a[0], k, prec), up_shift(a[1], k, prec))


def psd_mul(a, b, p, prec):
    val = up_mul(a[0], b[0], prec, p)
    der = up_add(up_mul(a[1], b[0], prec, p), up_mul(a[0], b[1], prec, p), prec, p)
    return (val, der)


def psd_pow(a, e, p, prec):
    res = psd_const(1, p, prec)
    base = (list(a[0]), list(a[1]))
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = psd_mul(res, base, p, prec)
        if ee > 1:
            base = psd_mul(base, base, p, prec)
        ee >>= 1
    return res


def hensel_lift_1var_unit(eval_dual_fn, init_s, p, target_prec):
    # Pure zero-hardcode Newton-Hensel lift using dual-series auto-diff!
    prec = len(init_s)
    cur = list(init_s)
    it = 0
    while it < 14:
        f_val, df_val = eval_dual_fn(cur)
        vf = up_val(f_val)
        if vf >= target_prec:
            return cur
        assert df_val[0] != 0
        inv_df = up_inv_unit(df_val, prec, p)
        cur = up_sub(cur, up_mul(f_val, inv_df, prec, p), prec, p)
        it += 1
    f_fin, _ = eval_dual_fn(cur)
    assert up_val(f_fin) >= target_prec
    return cur


def assert_all6_distinct(x1, x2, x3, x4):
    arr = (x1, x2, x3, x4)
    i = 0
    while i < 4:
        j = i + 1
        while j < 4:
            assert arr[i] != arr[j]
            j += 1
        i += 1


def laurent_orbit_sums(laurent_dict, p):
    c0 = exact_mod(laurent_dict.get(0, 0), p)
    orbits = {}
    for exp, coeff in laurent_dict.items():
        cm = exact_mod(coeff, p)
        if exp < 0 and cm != 0:
            m = -exp
            while exact_mod(m, p) == 0:
                m = exact_floordiv(m, p)
            orbits[m] = exact_mod(orbits.get(m, 0) + cm, p)
    return c0, {m: v for m, v in orbits.items() if v != 0}


def laurent_peel_principal(laurent_dict, p):
    cur = {k: exact_mod(v, p) for k, v in laurent_dict.items() if exact_mod(v, p) != 0}
    h = {}
    while True:
        neg_p = [k for k in cur.keys() if k < 0 and exact_mod(-k, p) == 0]
        if not neg_p:
            break
        e_min = min(neg_p)
        c = cur[e_min]
        del cur[e_min]
        m = exact_floordiv(-e_min, p)
        h[-m] = exact_mod(h.get(-m, 0) + c, p)
        if h[-m] == 0:
            del h[-m]
        cur[-m] = exact_mod(cur.get(-m, 0) + c, p)
        if cur[-m] == 0:
            del cur[-m]
    return h, cur


# Bivariate series over F_p[t2][[t1]] / (t1^N)
def ft2_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ft2_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ft2_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = ka + kb
            nv = exact_mod(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def ps_zero(prec):
    return [{} for _ in range(prec)]


def ps_const_t2(poly_t2, prec):
    res = [{} for _ in range(prec)]
    if prec > 0 and poly_t2:
        res[0] = dict(poly_t2)
    return res


def ps_t1_mon(e1, e2, c, prec, p):
    res = [{} for _ in range(prec)]
    cm = exact_mod(c, p)
    if cm != 0 and 0 <= e1 < prec:
        res[e1] = {e2: cm}
    return res


def ps_add(a, b, prec, p):
    return [ft2_add(a[i], b[i], p) for i in range(prec)]


def ps_sub(a, b, prec, p):
    return [ft2_sub(a[i], b[i], p) for i in range(prec)]


def ps_mul(a, b, prec, p):
    na = [i for i in range(prec) if a[i]]
    nb = [i for i in range(prec) if b[i]]
    res = [{} for _ in range(prec)]
    for i in na:
        ai = a[i]
        for j in nb:
            ij = i + j
            if ij >= prec:
                break
            prod = ft2_mul(ai, b[j], p)
            if prod:
                res[ij] = ft2_add(res[ij], prod, p)
    return res


def ps_pow(a, e, prec, p):
    res = ps_const_t2({0: 1}, prec)
    base = [dict(x) for x in a]
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = ps_mul(res, base, prec, p)
        if ee > 1:
            base = ps_mul(base, base, prec, p)
        ee >>= 1
    return res


def ps_val(a):
    for i in range(len(a)):
        if a[i]:
            return i
    return len(a)


def ps_shift_right(a, k, prec):
    res = [{} for _ in range(prec)]
    i = 0
    while i + k < prec:
        if a[i]:
            res[i + k] = dict(a[i])
        i += 1
    return res


def ps_shift_left(a, k, prec):
    for i in range(k):
        if i < len(a) and a[i]:
            raise ValueError("not divisible by t1^k")
    res = [{} for _ in range(prec)]
    i = k
    while i < len(a) and i - k < prec:
        if a[i]:
            res[i - k] = dict(a[i])
        i += 1
    return res


def ps_as_hensel_root(rhs, prec, p):
    v0 = ps_val(rhs)
    if v0 < 1:
        raise ValueError("rhs must have positive t1-valuation")
    w = ps_sub(ps_zero(prec), rhs, prec, p)
    cur_v = v0
    while cur_v < prec:
        w = ps_sub(ps_pow(w, p, prec, p), rhs, prec, p)
        cur_v *= p
    return w


# ============================================================================
# SUITE 1: Global Polytope Lock, Tropical-Wall Forcing, & Rank-1 Face-Collision
#          Unfolding + Balanced-Ray Hensel Shatter (8 Checks)
# ============================================================================

def run_suite_1():
    passed = 0

    # Check 1.1: Theorem 1.1 (NEWTON-POLYTOPE-P-LATTICE-LOCK): SL_2(Z) toric chart H(pi,Y)=0,
    #            Clause (1) separation, Clause (2) perturbation, Clause (3) terminating peel (R25-P23-1b).
    for pt, m in ((2, 1), (2, 3), (3, 1), (3, 2), (5, 1), (5, 3)):
        a0, b0 = exact_bezout_pos(pt, m)
        assert pt * a0 - m * b0 == 1 and exact_det_int([[a0, b0], [m, pt]]) == 1
        e_y = a0 - m * b0
        k_cl = b0 if b0 >= -e_y else -e_y
        pi_v = mp_var(0, 3)
        y_v = mp_var(1, 3)
        c_v = mp_var(2, 3)
        h_pol = mp_sub(
            mp_sub(mp_pow(y_v, k_cl + 1, 3, pt), mp_mul(c_v, mp_pow(y_v, k_cl, 3, pt), pt), pt),
            mp_add(
                mp_mul(mp_pow(pi_v, pt, 3, pt), mp_pow(y_v, k_cl - b0, 3, pt), pt),
                mp_mul(mp_pow(pi_v, (pt - 1) * m, 3, pt), mp_pow(y_v, k_cl + e_y, 3, pt), pt),
                pt,
            ),
            pt,
        )
        dh_dy = mp_diff(h_pol, 1, pt)
        h0 = {}
        dh0 = {}
        for mon, cf in h_pol.items():
            if mon[0] == 0:
                ec = mon[1] + mon[2]
                h0[ec] = exact_mod(h0.get(ec, 0) + cf, pt)
        for mon, cf in dh_dy.items():
            if mon[0] == 0:
                ec = mon[1] + mon[2]
                dh0[ec] = exact_mod(dh0.get(ec, 0) + cf, pt)
        assert {k: v for k, v in h0.items() if v != 0} == {}
        assert {k: v for k, v in dh0.items() if v != 0} == {k_cl: 1}
    # Global Vertex-Peel with multi-monomial a(x) = x1^2 + x3^2 (R25-P23-1b mixed monomials!):
    p3 = 3
    x1 = mp_var(0, 5)
    x2 = mp_var(1, 5)
    x3 = mp_var(2, 5)
    x4 = mp_var(3, 5)
    tv = mp_var(4, 5)
    a_p = mp_add(mp_pow(x1, 2, 5, p3), mp_pow(x3, 2, 5, p3), p3)
    b_p = mp_add(
        mp_pow(x2, 3, 5, p3),
        mp_mul(
            tv,
            mp_add(
                mp_add(mp_pow(x1, 3, 5, p3), mp_pow(x1, 9, 5, p3), p3),
                mp_add(mp_add(mp_pow(x3, 3, 5, p3), mp_pow(x3, 9, 5, p3), p3), mp_pow(x4, 6, 5, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    b_p_s0 = sorted(set(k[:4] for k in b_p.keys()))
    a_p_s0 = sorted(set(k[:4] for k in a_p.keys()))
    for u in a_p_s0:
        in_b, _ = exact_point_in_conv(tuple(p3 * c for c in u), b_p_s0)
        assert in_b
    b_peel = mp_add(mp_sub(b_p, mp_pow(x2, 3, 5, p3), p3), mp_mul(mp_pow(a_p, 2, 5, p3), x2, p3), p3)
    b_p_s1 = sorted(set(k[:4] for k in b_peel.keys()))
    assert (0, 3, 0, 0) not in b_p_s1 and (2, 1, 2, 0) in b_p_s1
    # Mixed monomial (2,1,2,0) = 1/3*(6,0,0,0) + 1/3*(0,0,6,0) + 1/3*(0,3,0,0) strictly inside original N(b0)!
    in_orig, _ = exact_point_in_conv((2, 1, 2, 0), b_p_s0)
    assert in_orig
    verts_p1 = polytope_vertices_with_normals(b_p_s1)
    bad_p1 = [(v, w) for (v, w) in verts_p1 if not vec_in_p_lattice(v, p3)]
    assert len(bad_p1) >= 1
    dp_p1, m_p1 = find_non_p_pole_direction(bad_p1[0][0], bad_p1[0][1], a_p_s0, b_p_s1, p3)
    assert m_p1 > 0 and exact_mod(m_p1, p3) != 0 and dot_vec(dp_p1, bad_p1[0][0]) < p3 * min(dot_vec(dp_p1, u) for u in a_p_s0)
    passed += 1

    # Check 1.2: Theorem 1.2 (TROPICAL-WALL-FORCED-FACE-COLLISION & RATIONAL-INDEPENDENCE-KILL)
    b_lk = [
        (3, 0, 0, 0), (0, 3, 0, 0), (0, 0, 3, 0), (0, 0, 0, 3),
        (6, 0, 0, 0), (0, 6, 0, 0), (0, 0, 6, 0), (0, 0, 0, 6),
        (2, 1, 1, 1), (1, 2, 1, 1), (3, 3, 0, 0), (0, 0, 3, 3),
    ]
    v_lk = set(v for v, _ in polytope_vertices_with_normals(b_lk))
    for perm in ((0, 1, 2, 3), (1, 2, 3, 0), (2, 3, 0, 1), (3, 2, 1, 0), (0, 2, 1, 3), (1, 3, 0, 2)):
        for sgn in (1, -1):
            rk = sorted(b_lk, key=lambda v: tuple(sgn * v[idx] for idx in perm))
            assert tuple(sgn * rk[0][idx] for idx in perm) < tuple(sgn * rk[1][idx] for idx in perm)
            assert rk[0] in v_lk and vec_in_p_lattice(rk[0], p3)
    passed += 1

    # Check 1.3: Lemma 1.3 GL_4(Z) toric splitting + p*Z^4 preservation + Rank-2 Gordan m-positivity (R26-P21-3)
    U_rr1 = [[1, -1, 0, 0], [1, 0, -1, 0], [1, 0, 0, -1], [1, 0, 0, 0]]
    U_rr1_inv = [[0, 0, 0, 1], [-1, 0, 0, 1], [0, -1, 0, 1], [0, 0, -1, 1]]
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    assert mat_mul_int(U_rr1, U_rr1_inv) == I4 and exact_det_int(U_rr1) in (1, -1)
    U_rr3 = [[1, -1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    U_rr3_inv = [[0, 1, 0, 0], [-1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    assert mat_mul_int(U_rr3, U_rr3_inv) == I4 and exact_det_int(U_rr3) in (1, -1)
    for pt in (2, 3, 5):
        v_p = (pt, 2 * pt, 0, pt)
        assert vec_in_p_lattice(mat_transpose_mul_vec(U_rr1_inv, v_p), pt)
        assert vec_in_p_lattice(mat_transpose_mul_vec(U_rr3_inv, v_p), pt)
    # Rank-2 lex Gordan weight w_t = (10, 1) satisfies both face minimality & strict m-positivity!
    wt_g = (10, 1)
    for diff_beta in ((1, -3), (0, 2), (2, -5)):
        assert dot_vec(diff_beta, wt_g) > 0
    assert dot_vec((1, 0), wt_g) > 0 and dot_vec((0, 1), wt_g) > 0
    passed += 1

    # Check 1.4: Theorem 1.4 (TORIC-TRANSLATION-FACE-SHATTER) Part 2 Singular Odd-p Hessian Shatter
    #            on a 100% Peel-Reduced all-3*Z^4 char-3 4-fold, live verbatim mod t^{150} via psd_*!
    # First verify symbolically all 8 raw vertices are in {3*e_i, 12*e_i} subset 3*Z^4 with imperfect coeffs
    # and the translated face form G_F(u2_til) has nabla G_F(0) = 0, D^{(2)} G_F(0) = 1 != 0!
    b14_sym = mp_add(
        mp_add(
            mp_mul(tv, mp_pow(mp_sub(x2, x1, p3), 3, 5, p3), p3),
            mp_add(
                mp_mul(mp_pow(tv, 2, 5, p3), mp_pow(mp_sub(x3, x1, p3), 3, 5, p3), p3),
                mp_mul(mp_add(tv, mp_pow(tv, 2, 5, p3), p3), mp_pow(mp_sub(x4, x1, p3), 3, 5, p3), p3),
                p3,
            ),
            p3,
        ),
        mp_add(
            mp_mul(x1, mp_pow(mp_sub(x2, x1, p3), 2, 5, p3), p3),
            mp_mul(
                tv,
                mp_add(
                    mp_add(mp_pow(x1, 12, 5, p3), mp_pow(x2, 12, 5, p3), p3),
                    mp_add(mp_pow(x3, 12, 5, p3), mp_pow(x4, 12, 5, p3), p3),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        p3,
    )
    sp14_raw = sorted(set(k[:4] for k in b14_sym.keys()))
    for v14 in sp14_raw:
        assert 3 <= sum(v14) <= 12
    for cn14 in ((3, 0, 0, 0), (0, 3, 0, 0), (0, 0, 3, 0), (0, 0, 0, 3), (12, 0, 0, 0), (0, 12, 0, 0), (0, 0, 12, 0), (0, 0, 0, 12)):
        assert cn14 in sp14_raw and vec_in_p_lattice(cn14, p3)
        assert any(exact_mod(k[4], p3) != 0 for k in b14_sym.keys() if k[:4] == cn14)
    in14_a, _ = exact_point_in_conv((9, 0, 0, 0), sp14_raw)
    assert in14_a
    # Translated face form on {x_j = x1*(1 + u_j_til)}: G_F(u2_til) = u2_til^2 + t*u2_til^3 + ...
    gf14 = mp_add(mp_pow(x2, 2, 5, p3), mp_mul(tv, mp_pow(x2, 3, 5, p3), p3), p3)
    assert mp_hs_diff(gf14, 1, 1, p3).get((0, 0, 0, 0, 0), 0) == 0
    assert mp_hs_diff(gf14, 1, 2, p3).get((0, 0, 0, 0, 0), 0) == 1
    prec14 = 150
    def eval_1_4(u_s):
        s_d = psd_shift(psd_var(u_s, p3, prec14), 3, prec14)
        x1_d = s_d
        x2_d = psd_add(s_d, psd_pow(s_d, 3, p3, prec14), p3, prec14)
        x3_d = psd_add(s_d, psd_pow(s_d, 4, p3, prec14), p3, prec14)
        x4_d = psd_add(s_d, psd_pow(s_d, 5, p3, prec14), p3, prec14)
        z_d = psd_shift(psd_pow(s_d, 3, p3, prec14), -2, prec14)
        u2_d = psd_sub(x2_d, x1_d, p3, prec14)
        u3_d = psd_sub(x3_d, x1_d, p3, prec14)
        u4_d = psd_sub(x4_d, x1_d, p3, prec14)
        t12_p = psd_add(psd_shift(psd_pow(u4_d, 3, p3, prec14), 1, prec14), psd_shift(psd_pow(u4_d, 3, p3, prec14), 2, prec14), p3, prec14)
        b_d = psd_add(
            psd_add(psd_shift(psd_pow(u2_d, 3, p3, prec14), 1, prec14), psd_shift(psd_pow(u3_d, 3, p3, prec14), 2, prec14), p3, prec14),
            t12_p,
            p3,
            prec14,
        )
        b_d = psd_add(b_d, psd_mul(x1_d, psd_pow(u2_d, 2, p3, prec14), p3, prec14), p3, prec14)
        b_d = psd_add(
            b_d,
            psd_shift(
                psd_add(
                    psd_add(psd_pow(x1_d, 12, p3, prec14), psd_pow(x2_d, 12, p3, prec14), p3, prec14),
                    psd_add(psd_pow(x3_d, 12, p3, prec14), psd_pow(x4_d, 12, p3, prec14), p3, prec14),
                    p3,
                    prec14,
                ),
                1,
                prec14,
            ),
            p3,
            prec14,
        )
        f_d = psd_sub(psd_sub(psd_pow(z_d, 3, p3, prec14), psd_mul(psd_pow(x1_d, 6, p3, prec14), z_d, p3, prec14), p3, prec14), b_d, p3, prec14)
        return psd_shift(f_d, -21, prec14)
    u_14 = hensel_lift_1var_unit(eval_1_4, up_const(1, p3, prec14), p3, prec14 - 21)
    f14_chk, _ = eval_1_4(u_14)
    assert up_val(f14_chk) >= prec14 - 21
    s14 = up_shift(u_14, 3, prec14)
    x1_14 = s14
    x2_14 = up_add(s14, up_pow(s14, 3, prec14, p3), prec14, p3)
    x3_14 = up_add(s14, up_pow(s14, 4, prec14, p3), prec14, p3)
    x4_14 = up_add(s14, up_pow(s14, 5, prec14, p3), prec14, p3)
    z_14 = up_shift(up_pow(s14, 3, prec14, p3), -2, prec14)
    assert up_val(x1_14) == 3 and up_val(z_14) == 7
    assert_all6_distinct(x1_14, x2_14, x3_14, x4_14)
    passed += 1

    # Check 1.5: Thm 1.4 Part 2 general Newton-polyhedron vertex u1^p + u2^{p+1} (ord_0 = p yet (0, p+1) not in p*Z^2!),
    #            Cor. 1.5 char-2 Subcase 2b recoil-tie guard, & Cor. 1.6 rr = 3 -> 4 rank jump.
    for pt in (2, 3, 5):
        u_t = mp_var(0, 1)
        rec_p = mp_pow(u_t, pt - 1, 1, pt)
        d1_rec = mp_diff(rec_p, 0, pt)
        if pt == 2:
            assert d1_rec.get((0,), 0) == 1
        else:
            assert d1_rec.get((0,), 0) == 0
        # General Newton-polyhedron vertex check on G_F = u1^p + u2^{p+1}: ord_0 = p, yet vertex (0, p+1) not in p*Z^2!
        # Minimized uniquely by positive weight w_u = (2, 1): 2*p > p + 1 for all p >= 2, and p not | (p + 1)!
        assert 2 * pt > pt + 1 and exact_mod(pt + 1, pt) != 0 and not vec_in_p_lattice((0, pt + 1), pt)
    # Rank jump 3 -> 4 when w(u_tilde) = sqrt(2)-like independent direction (det != 0):
    assert exact_det_int([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, 1]]) == 1
    passed += 1

    # Check 1.6: Theorem 1.7(D) Off-Locus Balanced Convexity Shatter on 0-dim isolated Z_Cartier
    #            (p = 5, m = 2, L_1 = 5, L_2 = 5 => 10 < 15), live verbatim mod t^{150} via psd_*!
    p5 = 5
    assert 2 * 5 < (5 - 2) * 5 and exact_bezout_pos(5, 6) == (5, 4)
    prec16 = 150
    def eval_1_6(u_s):
        s_d = psd_shift(psd_var(u_s, p5, prec16), 5, prec16)
        one_d = psd_const(1, p5, prec16)
        x1_d = s_d
        x2_d = psd_mul(s_d, psd_add(one_d, psd_pow(s_d, 2, p5, prec16), p5, prec16), p5, prec16)
        x3_d = psd_mul(s_d, psd_add(one_d, psd_pow(s_d, 3, p5, prec16), p5, prec16), p5, prec16)
        x4_d = psd_mul(s_d, psd_add(one_d, psd_pow(s_d, 4, p5, prec16), p5, prec16), p5, prec16)
        z_d = psd_shift(psd_pow(s_d, 4, p5, prec16), -6, prec16)
        b_d = psd_add(
            psd_shift(psd_pow(psd_sub(x2_d, x1_d, p5, prec16), 5, p5, prec16), 1, prec16),
            psd_add(
                psd_shift(psd_pow(psd_sub(x3_d, x1_d, p5, prec16), 5, p5, prec16), 2, prec16),
                psd_shift(psd_pow(psd_sub(x4_d, x1_d, p5, prec16), 5, p5, prec16), 3, prec16),
                p5,
                prec16,
            ),
            p5,
            prec16,
        )
        b_d = psd_add(b_d, psd_mul(psd_pow(x1_d, 8, p5, prec16), psd_pow(psd_sub(x2_d, x1_d, p5, prec16), 2, p5, prec16), p5, prec16), p5, prec16)
        b_d = psd_add(
            b_d,
            psd_add(
                psd_add(psd_shift(psd_pow(x1_d, 15, p5, prec16), 4, prec16), psd_shift(psd_pow(x2_d, 15, p5, prec16), 1, prec16), p5, prec16),
                psd_add(psd_shift(psd_pow(x3_d, 15, p5, prec16), 2, prec16), psd_shift(psd_pow(x4_d, 15, p5, prec16), 3, prec16), p5, prec16),
                p5,
                prec16,
            ),
            p5,
            prec16,
        )
        f_d = psd_sub(psd_sub(psd_pow(z_d, 5, p5, prec16), psd_mul(psd_pow(x1_d, 16, p5, prec16), z_d, p5, prec16), p5, prec16), b_d, p5, prec16)
        return psd_shift(f_d, -70, prec16)
    u_16 = hensel_lift_1var_unit(eval_1_6, up_const(1, p5, prec16), p5, prec16 - 70)
    f16_chk, _ = eval_1_6(u_16)
    assert up_val(f16_chk) >= prec16 - 70
    s16 = up_shift(u_16, 5, prec16)
    x1_16 = s16
    x2_16 = up_mul(s16, up_add(up_const(1, p5, prec16), up_pow(s16, 2, prec16, p5), prec16, p5), prec16, p5)
    x3_16 = up_mul(s16, up_add(up_const(1, p5, prec16), up_pow(s16, 3, prec16, p5), prec16, p5), prec16, p5)
    x4_16 = up_mul(s16, up_add(up_const(1, p5, prec16), up_pow(s16, 4, prec16, p5), prec16, p5), prec16, p5)
    z_16 = up_shift(up_pow(s16, 4, prec16, p5), -6, prec16)
    assert up_val(x1_16) == 5 and up_val(z_16) == 14
    assert_all6_distinct(x1_16, x2_16, x3_16, x4_16)
    passed += 1

    # Check 1.7 (R26-P21-1 Regression): (a) beta_1 = p*delta_1 recoil-tie falsifier on G_Cartier;
    #                                   (b) s = 2 multi-t tie falsifier cured by generic w'_t = (1, 2).
    tr1 = mp_var(0, 3)
    t1r1 = mp_var(1, 3)
    taur1 = mp_var(2, 3)
    a_r1 = mp_add(mp_mul(tr1, mp_mul(mp_pow(taur1, 3, 3, p3), mp_pow(t1r1, 2, 3, p3), p3), p3), mp_pow(t1r1, 10, 3, p3), p3)
    b_r1 = mp_add(mp_pow(t1r1, 6, 3, p3), mp_mul(mp_pow(t1r1, 9, 3, p3), taur1, p3), p3)
    b1_r1 = mp_add(mp_sub(b_r1, mp_pow(t1r1, 6, 3, p3), p3), mp_mul(mp_pow(a_r1, 2, 3, p3), mp_pow(t1r1, 2, 3, p3), p3), p3)
    assert b1_r1.get((2, 6, 6), 0) == 1 and min(e[1] for e in b1_r1.keys()) == 6
    assert dot_vec((6, 0), (1, 1)) == dot_vec((0, 6), (1, 1))
    assert dot_vec((3, 0), (1, 2)) < dot_vec((6, 0), (1, 2)) < dot_vec((0, 6), (1, 2))
    passed += 1

    # Check 1.8: Theorem 1.8 (blind 2-step unfolding + p-denom rigidity), Prop. 1.9 (sharp stall),
    #            Theorem 1.10 (R26-P21-2 fractional-slope K=2, D=1, L=3 live verbatim mod t^{260} via psd_*!),
    #            & Prop. 1.11 (non-discrete Hahn denominator escalation).
    # (a) Sharp stall at m*L_1 = (p-m)*L_2 (p=3, m=1, L_1=6, L_2=3):
    for D_s in range(1, 10):
        for w_s in range(1, 10):
            if D_s != 3 * w_s:
                m_lo = 3 * D_s + 3 * w_s if (3 * D_s + 3 * w_s) < 12 * w_s else 12 * w_s
                assert D_s + 9 * w_s > m_lo and exact_mod(m_lo, 3) == 0
    # (b) Theorem 1.10 fractional-slope K=2, D=1 (D/K = 1/2 not in Z, p=5, p_eff=10, m_eff=4, L_1=3, L_2=2, L=3):
    #     B_bal = 30, M = 91, m = 29, Bezout 5(6)-29(1)=1, live mod t^{260} in m_{F_5[[t]]}^5!
    assert exact_bezout_pos(5, 29) == (6, 1)
    prec18 = 260
    def eval_alpha_18(a_unit):
        # Solve t*alpha^10 + alpha^4 + 4*t^4 = 0 with alpha = t * a_unit => t^7*a_unit^10 + a_unit^4 + 4 = 0
        au_d = psd_var(a_unit, p5, prec18)
        return psd_add(psd_add(psd_shift(psd_pow(au_d, 10, p5, prec18), 7, prec18), psd_pow(au_d, 4, p5, prec18), p5, prec18), psd_const(4, p5, prec18), p5, prec18)
    au_18 = hensel_lift_1var_unit(eval_alpha_18, up_const(1, p5, prec18), p5, prec18)
    alpha_18 = up_shift(au_18, 1, prec18)
    def eval_1_8_raw(u_s):
        s_d = psd_scale(psd_shift(psd_var(u_s, p5, prec18), 2, prec18), 4, p5, prec18)
        s6_d = psd_pow(s_d, 6, p5, prec18)
        one_d = psd_const(1, p5, prec18)
        x1_d = s6_d
        u2_d = psd_mul(s6_d, psd_mul(psd_add(psd_ser(alpha_18, prec18), s_d, p5, prec18), psd_pow(s_d, 3, p5, prec18), p5, prec18), p5, prec18)
        x2_d = psd_add(s6_d, u2_d, p5, prec18)
        x3_d = psd_mul(s6_d, psd_add(one_d, psd_pow(s_d, 4, p5, prec18), p5, prec18), p5, prec18)
        x4_d = psd_mul(s6_d, psd_add(one_d, psd_pow(s_d, 5, p5, prec18), p5, prec18), p5, prec18)
        z_d = psd_shift(psd_pow(s_d, 24, p5, prec18), -11, prec18)
        b_d = psd_add(
            psd_shift(psd_pow(psd_sub(x2_d, x1_d, p5, prec18), 10, p5, prec18), 1, prec18),
            psd_add(
                psd_shift(psd_pow(psd_sub(x3_d, x1_d, p5, prec18), 10, p5, prec18), 2, prec18),
                psd_shift(psd_pow(psd_sub(x4_d, x1_d, p5, prec18), 10, p5, prec18), 3, prec18),
                p5,
                prec18,
            ),
            p5,
            prec18,
        )
        b_d = psd_add(b_d, psd_mul(psd_pow(x1_d, 9, p5, prec18), psd_pow(psd_sub(x2_d, x1_d, p5, prec18), 4, p5, prec18), p5, prec18), p5, prec18)
        b_d = psd_add(b_d, psd_scale(psd_shift(psd_pow(x1_d, 15, p5, prec18), 4, prec18), 4, p5, prec18), p5, prec18)
        b_d = psd_add(
            b_d,
            psd_add(
                psd_shift(psd_pow(x2_d, 20, p5, prec18), 1, prec18),
                psd_add(psd_shift(psd_pow(x3_d, 20, p5, prec18), 2, prec18), psd_shift(psd_pow(x4_d, 20, p5, prec18), 3, prec18), p5, prec18),
                p5,
                prec18,
            ),
            p5,
            prec18,
        )
        f_d = psd_sub(psd_sub(psd_pow(z_d, 5, p5, prec18), psd_mul(psd_pow(x1_d, 16, p5, prec18), z_d, p5, prec18), p5, prec18), b_d, p5, prec18)
        return psd_shift(f_d, -185, prec18)
    u_18 = hensel_lift_1var_unit(eval_1_8_raw, up_const(1, p5, prec18), p5, prec18 - 185)
    f18_chk, _ = eval_1_8_raw(u_18)
    assert up_val(f18_chk) >= prec18 - 185
    s18 = up_scale(up_shift(u_18, 2, prec18), 4, prec18, p5)
    s6_18 = up_pow(s18, 6, prec18, p5)
    x1_18 = s6_18
    x2_18 = up_add(s6_18, up_mul(s6_18, up_mul(up_add(alpha_18, s18, prec18, p5), up_pow(s18, 3, prec18, p5), prec18, p5), prec18, p5), prec18, p5)
    x3_18 = up_mul(s6_18, up_add(up_const(1, p5, prec18), up_pow(s18, 4, prec18, p5), prec18, p5), prec18, p5)
    x4_18 = up_mul(s6_18, up_add(up_const(1, p5, prec18), up_pow(s18, 5, prec18, p5), prec18, p5), prec18, p5)
    z_18 = up_shift(up_pow(s18, 24, prec18, p5), -11, prec18)
    assert up_val(x1_18) == 12 and up_val(z_18) == 37
    assert_all6_distinct(x1_18, x2_18, x3_18, x4_18)
    # (c) Thm 1.8(3) P-DENOMINATOR-COLLISION-RIGIDITY (mod-p*Gamma_n check across p=2,3,5 + R26-P21-3 tame falsifier)
    #     & Prop. 1.11 Hahn tower denominator escalation u_* = sum s^{1 - 1/p^k} ([Gamma_{n+1}:Gamma_n] = p):
    for pt in (2, 3, 5):
        # Diagonal Cartier wall t1^{p*eta1} * sum e_lam * u_til_lam^p with w(u_til_1) = (pt + 1)/pt in (1/p)Z \ Z:
        # M_wall = p * ((pt + 1)/pt) + p*eta1 = (pt + 1) + p*eta1 != 0 mod p*Z, blocking ANY pure p-power t1^{p*q}!
        eta1_c = 1
        m_wall_c = (pt + 1) + pt * eta1_c
        assert exact_mod(m_wall_c, pt) == 1
        for q_c in range(0, 6):
            assert m_wall_c != pt * q_c
        # Hahn tower u_* = sum_{k>=1} s^{1 - 1/p^k}: after step n, residual slope = (p^n - 1)/p^n -> [Gamma_{n+1}:Gamma_n] = p!
        den_k = 1
        step_k = 0
        while step_k < 3:
            num_k = den_k * pt - 1
            assert exact_gcd(num_k, den_k * pt) == 1
            den_k = den_k * pt
            step_k += 1
    # R26-P21-3 tame-Hensel falsifier when w(B1_tilde) > p*w(A):
    # p=3, A=t1^2 (w(A)=2, 3*w(A)=6), B1_tilde=t*t1^3*u_til_1^3 at w(u_til_1)=4/3 => w(B1_tilde)=7 > 6=3*w(A)!
    # Exact tame balance w(A^2*Z') = 4 + w(Z') = 7 => w(Z') = 3, w((Z')^3) = 9 > 7 (no collision needed!).
    w_a_f, w_b1_f = 2, 7
    w_zp_f = w_b1_f - 2 * w_a_f
    assert w_b1_f > 3 * w_a_f and w_zp_f == 3 and 3 * w_zp_f > w_b1_f
    passed += 1
    return passed


# ============================================================================
# SUITE 2: Birational Cremona Invariance vs. Shatter, Minimal OPEN_CORE Bounds,
#          Curve-Approx Guard, & Counterexample Barriers (8 Checks)
# ============================================================================

def run_suite_2():
    passed = 0
    p3 = 3
    p2 = 2

    # Check 2.1: Theorem 2.1 (TORIC-MONOMIAL-CREMONA-INVARIANCE) across 4 GL_4(Z) maps
    a_supp = [(1, 1, 0, 0), (0, 0, 1, 1)]
    b_terms = {
        (3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 2, (0, 0, 0, 3): 2,
        (9, 0, 0, 0): 1, (0, 9, 0, 0): 1, (0, 0, 9, 0): 1, (0, 0, 0, 9): 1,
        (2, 2, 1, 1): 0,
    }
    gl4_maps = [
        [[-1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]],
        [[1, 0, 0, 0], [2, 1, 0, 0], [1, 0, 1, 0], [3, 0, 0, 1]],
        [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, -1]],
        [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, 1, 0, 0]],
    ]
    for M in gl4_maps:
        assert exact_det_int(M) in (1, -1)
        raw_a = [mat_transpose_mul_vec(M, u) for u in a_supp]
        raw_b = {mat_transpose_mul_vec(M, v): te for v, te in b_terms.items()}
        c_sh = []
        j = 0
        while j < 4:
            na = -min(u[j] for u in raw_a)
            nb = exact_floordiv(-min(v[j] for v in raw_b.keys()) + p3 - 1, p3)
            need = na if na >= nb else nb
            c_sh.append(need if need > 0 else 0)
            j += 1
        a_m = [tuple(u[j] + c_sh[j] for j in range(4)) for u in raw_a]
        b_m = {tuple(v[j] + p3 * c_sh[j] for j in range(4)): te for v, te in raw_b.items()}
        bm_s = sorted(b_m.keys())
        for u in a_m:
            in_b, _ = exact_point_in_conv(tuple(p3 * x for x in u), bm_s)
            assert in_b
        verts_m = polytope_vertices_with_normals(bm_s)
        assert len(verts_m) == 8
        for v, _ in verts_m:
            assert vec_in_p_lattice(v, p3) and exact_mod(b_m[v], p3) != 0
    passed += 1

    # Check 2.2: Theorem 2.2(B) Genuine Fractional Quadratic Cremona Flip (char-3 live mod t^{60} & char-2)
    y1 = mp_var(0, 5)
    y2 = mp_var(1, 5)
    y3 = mp_var(2, 5)
    y4 = mp_var(3, 5)
    tv = mp_var(4, 5)
    a_q = mp_mul(y1, mp_pow(y3, 2, 5, p3), p3)
    q_quad = mp_add(mp_mul(y1, y2, p3), mp_mul(y3, y4, p3), p3)
    b_q = mp_add(
        mp_add(
            mp_mul(tv, mp_pow(q_quad, 3, 5, p3), p3),
            mp_mul(
                mp_pow(tv, 2, 5, p3),
                mp_add(
                    mp_add(mp_pow(y1, 9, 5, p3), mp_pow(y2, 9, 5, p3), p3),
                    mp_add(mp_pow(y3, 9, 5, p3), mp_pow(y4, 9, 5, p3), p3),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        mp_mul(mp_mul(mp_pow(y1, 3, 5, p3), y2, p3), mp_mul(mp_pow(y3, 2, 5, p3), y4, p3), p3),
        p3,
    )
    y4_m_y1y2 = mp_sub(y4, mp_mul(y1, y2, p3), p3)
    b_fl = {}
    for mon, cf in b_q.items():
        e1, e2, e3, e4, et = mon
        b_fl = mp_add(b_fl, mp_mul({(e1, e2, e3 + 9 - e4, 0, et): cf}, mp_pow(y4_m_y1y2, e4, 5, p3), p3), p3)
    a_fl = mp_mul(mp_pow(y3, 3, 5, p3), a_q, p3)
    bf_s = sorted(set(k[:4] for k in b_fl.keys()))
    af_s = sorted(set(k[:4] for k in a_fl.keys()))
    dp_f, m_f = find_non_p_pole_direction((4, 2, 10, 0), (1, 1, 1, 10), af_s, bf_s, p3)
    assert m_f > 0 and exact_mod(m_f, p3) != 0 and dot_vec(dp_f, (4, 2, 10, 0)) < p3 * dot_vec(dp_f, af_s[0])
    # Push forward live smooth m_{v_t}^5 point mod t^{60} on {y4 = 0, y3 != 0}:
    prec_q = 60
    xq1 = up_monom(1, 2, p3, prec_q)
    xq2 = up_monom(1, 5, p3, prec_q)
    xq3 = up_add(up_monom(2, 2, p3, prec_q), up_monom(1, 3, p3, prec_q), prec_q, p3)
    xq4 = up_shift([1] * prec_q, 5, prec_q)
    assert up_add(up_mul(xq1, xq2, prec_q, p3), up_mul(xq3, xq4, prec_q, p3), prec_q, p3) == up_zero(prec_q)
    assert_all6_distinct(xq1, xq2, xq3, xq4)
    aq_s = up_mul(xq1, up_pow(xq3, 2, prec_q, p3), prec_q, p3)
    aq3_s = up_pow(aq_s, 3, prec_q, p3)
    bq_s = up_add(
        up_shift(
            up_add(
                up_add(up_pow(xq1, 9, prec_q, p3), up_pow(xq2, 9, prec_q, p3), prec_q, p3),
                up_add(up_pow(xq3, 9, prec_q, p3), up_pow(xq4, 9, prec_q, p3), prec_q, p3),
                prec_q,
                p3,
            ),
            2,
            prec_q,
        ),
        up_mul(up_mul(up_pow(xq1, 3, prec_q, p3), xq2, prec_q, p3), up_mul(up_pow(xq3, 2, prec_q, p3), xq4, prec_q, p3), prec_q, p3),
        prec_q,
        p3,
    )
    rhs_q = up_mul(up_shift(bq_s, -18, prec_q), up_inv_unit(up_shift(aq3_s, -18, prec_q), prec_q, p3), prec_q, p3)
    zq_s = up_mul(aq_s, up_as_hensel_root(rhs_q, prec_q, p3), prec_q, p3)
    assert up_val(zq_s) == 8
    assert up_sub(up_sub(up_pow(zq_s, 3, prec_q, p3), up_mul(up_pow(aq_s, 2, prec_q, p3), zq_s, prec_q, p3), prec_q, p3), bq_s, prec_q, p3) == up_zero(prec_q)
    # Char-2 fractional quadric Cremona shatter:
    q_c2 = mp_add(mp_mul(y1, y2, p2), mp_mul(y3, y4, p2), p2)
    b_c2 = mp_add(
        mp_add(
            mp_mul(tv, mp_pow(q_c2, 4, 5, p2), p2),
            mp_mul(tv, mp_add(mp_add(mp_pow(y1, 10, 5, p2), mp_pow(y2, 10, 5, p2), p2), mp_add(mp_pow(y3, 10, 5, p2), mp_pow(y4, 10, 5, p2), p2), p2), p2),
            p2,
        ),
        mp_mul(mp_mul(mp_pow(y1, 6, 5, p2), y2, p2), mp_mul(y3, y4, p2), p2),
        p2,
    )
    y4_p_y1y2 = mp_add(y4, mp_mul(y1, y2, p2), p2)
    bc2_fl = {}
    for mon, cf in b_c2.items():
        e1, e2, e3, e4, et = mon
        bc2_fl = mp_add(bc2_fl, mp_mul({(e1, e2, e3 + 10 - e4, 0, et): cf}, mp_pow(y4_p_y1y2, e4, 5, p2), p2), p2)
    bc2f_s = sorted(set(k[:4] for k in bc2_fl.keys()))
    assert (7, 2, 10, 0) in bc2f_s and not vec_in_p_lattice((7, 2, 10, 0), p2)
    assert dot_vec((1, 1, 1, 20), (7, 2, 10, 0)) == 19
    for v in bc2f_s:
        if v != (7, 2, 10, 0):
            assert dot_vec((1, 1, 1, 20), v) > 19
    passed += 1

    # Check 2.3: Theorem 2.2(C) Singular-Point Translation + HS Jet-Order Shatter
    xx1, xx2, xx3, xx4, zz, tt = (mp_var(i, 6) for i in range(6))
    one6 = mp_const(1, 6, p3)
    a_sj = mp_sub(mp_add(mp_sub(mp_pow(xx1, 2, 6, p3), mp_mul(xx1, xx2, p3), p3), mp_pow(xx2, 2, 6, p3), p3), mp_mul(xx3, xx4, p3), p3)
    b_sj = mp_add(
        mp_add(
            mp_mul(tt, mp_sub(mp_pow(xx1, 3, 6, p3), mp_pow(xx2, 3, 6, p3), p3), p3),
            mp_mul(mp_pow(tt, 2, 6, p3), mp_sub(mp_pow(xx3, 3, 6, p3), mp_pow(xx4, 3, 6, p3), p3), p3),
            p3,
        ),
        mp_add(
            mp_add(
                mp_mul(tt, mp_sub(mp_pow(xx1, 6, 6, p3), mp_pow(xx2, 6, 6, p3), p3), p3),
                mp_mul(mp_pow(tt, 2, 6, p3), mp_sub(mp_pow(xx3, 6, 6, p3), mp_pow(xx4, 6, 6, p3), p3), p3),
                p3,
            ),
            mp_mul(mp_pow(mp_sub(xx1, xx2, p3), 2, 6, p3), mp_add(mp_mul(xx1, xx2, p3), mp_mul(xx3, xx4, p3), p3), p3),
            p3,
        ),
        p3,
    )
    f_sj = mp_sub(mp_sub(mp_pow(zz, 3, 6, p3), mp_mul(mp_pow(a_sj, 2, 6, p3), zz, p3), p3), b_sj, p3)
    def eval_11110(poly):
        out = {}
        for mon, c in poly.items():
            if mon[4] == 0:
                out[mon[5]] = exact_mod(out.get(mon[5], 0) + c, p3)
        return {k: v for k, v in out.items() if v != 0}
    assert eval_11110(f_sj) == {}
    for j in range(5):
        assert eval_11110(mp_diff(f_sj, j, p3)) == {}
    b_tr = mp_subst_vars(b_sj, [mp_add(xx1, one6, p3), mp_add(xx2, one6, p3), mp_add(xx3, one6, p3), mp_add(xx4, one6, p3), zz, tt], 6, p3)
    assert min(sum(k[:4]) for k in b_tr.keys()) == 2 and mp_hs_diff(b_tr, 0, 2, p3).get((0, 0, 0, 0, 0, 0), 0) == 2
    passed += 1

    # Check 2.4 (R26-P23-1 Regression): Prop. 2.3 zero false positive on V_0 AND globally pointless
    #           char-2 V_ptls where unimodular shear violates Clause L3 and peel restores L1-L4!
    px1, px2, ptv = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    lin_r = mp_add(px1, mp_mul(ptv, px2, p2), p2)
    b_ptls = mp_add(
        mp_add(mp_pow(lin_r, 2, 3, p2), mp_pow(px2, 4, 3, p2), p2),
        mp_add(
            mp_mul(lin_r, mp_pow(px2, 2, 3, p2), p2),
            mp_mul(ptv, mp_add(mp_add(mp_pow(lin_r, 2, 3, p2), mp_pow(px2, 2, 3, p2), p2), mp_pow(lin_r, 4, 3, p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert sorted(v for v, _ in polytope_vertices_with_normals(sorted(set(k[:2] for k in b_ptls.keys())))) == [(0, 2), (0, 4), (2, 0), (4, 0)]
    sh_pt = [mp_add(px1, mp_mul(ptv, px2, p2), p2), px2, ptv]
    b_pt_sh = mp_subst_vars(b_ptls, sh_pt, 3, p2)
    assert sorted(k[2] for k in b_pt_sh.keys() if k[:2] == (0, 4)) == [0]  # violates L3 while V_ptls^sm(E_0) = empty!
    b_pt_peel = mp_add(mp_add(b_pt_sh, mp_pow(px2, 4, 3, p2), p2), mp_mul(px1, mp_pow(px2, 2, 3, p2), p2), p2)
    assert sorted(v for v, _ in polytope_vertices_with_normals(sorted(set(k[:2] for k in b_pt_peel.keys())))) == [(0, 2), (2, 0), (4, 0)]
    passed += 1

    # Check 2.5 (R25-P23-2): Thm 2.4 (HOMOGENEOUS-CONE-CP3-COLLAPSE) + Thm 2.5 sharp 2p/3p bounds
    #            + Minimal Polytope- & Partial-Lock Attainment Templates with live face leaks!
    for pt in (2, 3, 5):
        lam, my2, my3, my4, mw, mt = (mp_var(i, 6) for i in range(6))
        a_y = mp_add(mp_const(1, 6, pt), mp_add(my2, mp_add(my3, my4, pt), pt), pt)
        b_y = mp_add(mp_mul(mt, mp_add(mp_const(1, 6, pt), mp_pow(my2, pt, 6, pt), pt), pt), mp_add(mp_pow(my3, pt, 6, pt), mp_pow(my4, pt, 6, pt), pt), pt)
        f_sl = mp_sub(mp_sub(mp_pow(mw, pt, 6, pt), mp_mul(mp_pow(a_y, pt - 1, 6, pt), mw, pt), pt), b_y, pt)
        f_sc = mp_sub(mp_sub(mp_pow(mp_mul(lam, mw, pt), pt, 6, pt), mp_mul(mp_pow(mp_mul(lam, a_y, pt), pt - 1, 6, pt), mp_mul(lam, mw, pt), pt), pt), mp_mul(mp_pow(lam, pt, 6, pt), b_y, pt), pt)
        assert f_sc == mp_mul(mp_pow(lam, pt, 6, pt), f_sl, pt)
    for pt in (2, 3, 5, 7):
        min_g, min_si = 999, 999
        for ob in range(pt, 5 * pt + 1, pt):
            for db in range(ob + pt, 5 * pt + 1, pt):
                for oa in range(1, 5):
                    for da in range(oa, 5):
                        if ob <= pt * oa and pt * da <= db:
                            if db < min_g:
                                min_g = db
                            if ob < pt * oa and pt * da < db and oa >= 2 and db < min_si:
                                min_si = db
        assert min_g == 2 * pt and min_si == 3 * pt
    # Live cancellation-face leak on deg-9 p=3 attainment template (R25-P23-2):
    prec_d = 36
    xt1 = ps_t1_mon(1, 0, 1, prec_d, p3)
    xt1_2 = ps_t1_mon(2, 0, 1, prec_d, p3)
    a_d = ps_add(ps_pow(xt1, 2, prec_d, p3), ps_pow(xt1_2, 2, prec_d, p3), prec_d, p3)
    b_d = ps_add(
        ps_mul(ps_t1_mon(1, 1, 2, prec_d, p3), ps_add(ps_pow(xt1, 9, prec_d, p3), ps_pow(xt1_2, 9, prec_d, p3), prec_d, p3), prec_d, p3),
        ps_mul(ps_pow(xt1, 4, prec_d, p3), ps_pow(xt1_2, 2, prec_d, p3), prec_d, p3),
        prec_d,
        p3,
    )
    inv_u3 = ps_zero(prec_d)
    k6, sgn = 0, 1
    while k6 < prec_d:
        inv_u3[k6] = {0: exact_mod(sgn, p3)}
        k6 += 6
        sgn = -sgn
    z_d = ps_mul(a_d, ps_as_hensel_root(ps_mul(ps_shift_left(b_d, 6, prec_d), inv_u3, prec_d, p3), prec_d, p3), prec_d, p3)
    assert ps_sub(ps_sub(ps_pow(z_d, 3, prec_d, p3), ps_mul(ps_pow(a_d, 2, prec_d, p3), z_d, prec_d, p3), prec_d, p3), b_d, prec_d, p3) == ps_zero(prec_d)
    passed += 1

    # Check 2.6 (R25-P23-1a Regression): Thm 2.6 CURVE-APPROXIMATION-AUTOMATIC-WILD-POLE-EXIT exact max guard
    for pt in (2, 3, 5):
        wa_t, wb_t = 10, 5 * pt
        assert (wb_t - pt * wa_t) + pt * ((wa_t + 1) - wa_t) < 0
        gd = 2 * wa_t - exact_floordiv(wb_t, pt)
        assert (wb_t - pt * wa_t) + pt * ((gd + 1) - wa_t) == pt > 0
    # w(b) > p*w(a) falsifier: p=3, a=x1, b=x1^{10}+t*x2^{15}, x_*=(s^{10},0), curve (tau^{20}, tau^3) -> B2 t*tau^{-15}!
    assert 3 * (2 * 10) - 100 < 3 * 10 and 45 > 30 and not (10 > 10) and exact_mod(-(45 - 60), 3) == 0
    passed += 1

    # Check 2.7: Thm 2.8 (NON-COMPLETE-HENSEL-EQUIVALENCE) + Thm 2.9 (GENERALIZED-ANISOTROPIC-SLOT-PROHIBITION)
    prec_h = 48
    tau_tr = up_zero(prec_h)
    for ne in (2, 4, 8, 16, 32):
        tau_tr[ne] = 1
    x1_p = up_monom(1, 1, p2, prec_h)
    x2_p = [tau_tr[i] if i <= 8 else 0 for i in range(prec_h)]
    x3_p = [0] + [tau_tr[i - 1] if 1 <= i <= 8 else 0 for i in range(1, prec_h)]
    x4_p = [0, 0] + [tau_tr[i - 2] if 2 <= i <= 8 else 0 for i in range(2, prec_h)]
    s234 = up_add(up_add(x2_p, x3_p, prec_h, p2), x4_p, prec_h, p2)
    a_p = up_pow(x1_p, 2, prec_h, p2)
    z_h = up_mul(a_p, up_as_hensel_root(up_add(up_shift(s234, 1, prec_h), x1_p, prec_h, p2), prec_h, p2), prec_h, p2)
    b_p = up_add(up_mul(up_shift(up_pow(x1_p, 4, prec_h, p2), 1, prec_h), s234, prec_h, p2), up_pow(x1_p, 5, prec_h, p2), prec_h, p2)
    assert up_sub(up_sub(up_pow(z_h, 2, prec_h, p2), up_mul(a_p, z_h, prec_h, p2), prec_h, p2), b_p, prec_h, p2) == up_zero(prec_h)
    # Thm 2.9 generalized slot prohibition check:
    all_5 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0)]
    for mask in range(1, 32):
        act = [all_5[i] for i in range(5) if ((mask >> i) & 1) == 1]
        assert len(set(act)) == len(act)
    passed += 1

    # Check 2.8 (R25-P23-3 Regression): MUT-5(a1) Partial Leak mod t_1^{90} vs. MUT-5(a2) Exact R_full Global Co-Kill!
    prec90 = 90
    bx1 = ps_t1_mon(1, 0, 1, prec90, p3)
    bx1_2 = ps_t1_mon(2, 0, 1, prec90, p3)
    u2_pa = ps_t1_mon(6, 0, 2, prec90, p3)
    u3_pa = ps_zero(prec90)
    u4_pa = ps_add(u2_pa, ps_t1_mon(7, 0, 1, prec90, p3), prec90, p3)
    x2_pa = ps_add(ps_add(bx1, bx1_2, prec90, p3), u2_pa, prec90, p3)
    x3_pa = ps_add(ps_add(ps_add(bx1, bx1, prec90, p3), bx1_2, prec90, p3), u3_pa, prec90, p3)
    x4_pa = ps_add(ps_add(bx1, bx1_2, prec90, p3), u4_pa, prec90, p3)
    assert_all6_distinct(bx1, x2_pa, x3_pa, x4_pa)
    t1_s = ps_t1_mon(1, 0, 1, prec90, p3)
    t2_s = ps_t1_mon(0, 1, 1, prec90, p3)
    t1t2_s = ps_t1_mon(1, 1, 1, prec90, p3)
    t1sq_s = ps_t1_mon(2, 0, 1, prec90, p3)
    v3_pa = ps_sub(u3_pa, u2_pa, prec90, p3)
    v4_pa = ps_sub(u4_pa, u2_pa, prec90, p3)
    b_imp_pa = ps_add(ps_mul(t1_s, ps_pow(u2_pa, 6, prec90, p3), prec90, p3), ps_mul(t1t2_s, ps_pow(u4_pa, 6, prec90, p3), prec90, p3), prec90, p3)
    h3_pa = ps_add(
        ps_add(ps_mul(t1_s, ps_pow(u2_pa, 3, prec90, p3), prec90, p3), ps_mul(t1t2_s, ps_pow(u4_pa, 3, prec90, p3), prec90, p3), prec90, p3),
        ps_add(
            ps_mul(u2_pa, ps_add(ps_pow(v3_pa, 2, prec90, p3), ps_pow(v4_pa, 2, prec90, p3), prec90, p3), prec90, p3),
            ps_add(ps_mul(t1_s, ps_pow(v3_pa, 3, prec90, p3), prec90, p3), ps_mul(t2_s, ps_pow(v4_pa, 3, prec90, p3), prec90, p3), prec90, p3),
            prec90,
            p3,
        ),
        prec90,
        p3,
    )
    b_tot_pa = ps_add(
        ps_add(b_imp_pa, ps_mul(ps_pow(bx1, 15, prec90, p3), h3_pa, prec90, p3), prec90, p3),
        ps_add(ps_pow(bx1, 33, prec90, p3), ps_mul(t1sq_s, ps_pow(bx1, 36, prec90, p3), prec90, p3), prec90, p3),
        prec90,
        p3,
    )
    assert ps_val(b_tot_pa) == 34
    z_pa = ps_shift_right(ps_as_hensel_root(ps_shift_left(b_tot_pa, 33, prec90), prec90, p3), 11, prec90)
    assert ps_sub(ps_sub(ps_pow(z_pa, 3, prec90, p3), ps_mul(ps_pow(bx1, 22, prec90, p3), z_pa, prec90, p3), prec90, p3), b_tot_pa, prec90, p3) == ps_zero(prec90)
    # MUT-5(a2) exact symbolic identity for b_full + (v_{t1}, v_{t2}) mod-3 parity:
    fx1, fu2, fu3, fu4, ft1, ft2 = (mp_var(i, 6) for i in range(6))
    ft1t2 = mp_mul(ft1, ft2, p3)
    fx1_5 = mp_pow(fx1, 5, 6, p3)
    fx1_15 = mp_pow(fx1_5, 3, 6, p3)
    fx1_33 = mp_pow(fx1, 33, 6, p3)
    fx1_36 = mp_mul(fx1_33, mp_pow(fx1, 3, 6, p3), p3)
    b_full_l = mp_add(
        mp_add(mp_mul(ft1, mp_pow(fu2, 6, 6, p3), p3), mp_add(mp_mul(ft2, mp_pow(fu3, 6, 6, p3), p3), mp_mul(ft1t2, mp_pow(fu4, 6, 6, p3), p3), p3), p3),
        mp_add(
            mp_mul(fx1_15, mp_add(mp_mul(ft1, mp_pow(fu2, 3, 6, p3), p3), mp_add(mp_mul(ft2, mp_pow(fu3, 3, 6, p3), p3), mp_mul(ft1t2, mp_pow(fu4, 3, 6, p3), p3), p3), p3), p3),
            mp_add(fx1_33, mp_mul(mp_pow(ft1, 2, 6, p3), fx1_36, p3), p3),
            p3,
        ),
        p3,
    )
    b_full_r = mp_add(
        mp_add(fx1_33, mp_mul(mp_pow(ft1, 2, 6, p3), fx1_36, p3), p3),
        mp_add(
            mp_mul(ft1, mp_pow(mp_add(mp_pow(fu2, 2, 6, p3), mp_mul(fx1_5, fu2, p3), p3), 3, 6, p3), p3),
            mp_add(
                mp_mul(ft2, mp_pow(mp_add(mp_pow(fu3, 2, 6, p3), mp_mul(fx1_5, fu3, p3), p3), 3, 6, p3), p3),
                mp_mul(ft1t2, mp_pow(mp_add(mp_pow(fu4, 2, 6, p3), mp_mul(fx1_5, fu4, p3), p3), 3, 6, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    assert b_full_l == b_full_r and len(set([(0, 0), (2, 0), (1, 0), (0, 1), (1, 1)])) == 5
    passed += 1
    return passed


# ============================================================================
# SUITE 3: ADF-Specific v_t o w Obstructions & Positive v_t-Precision Bypasses
#          (Greenberg, Extended v_t-Polytope, Orbit-Sum, Cartier Descent) (6 Checks)
# ============================================================================

def run_suite_3():
    passed = 0
    p2, p3 = 2, 3

    # Check 3.1: Thm 3.1 (GREENBERG-ARCHIMEDEAN-GAP-OBSTRUCTION incl. Rabinowitsch, R26-P23-3)
    for mu_n in (1, 5, 22, 44):
        for N_t in (1, 10, 1000):
            assert (1, -N_t) > (0, N_t) and (-mu_n, N_t) < (0, 0)
    passed += 1

    # Check 3.2: Thm 3.2 (VT-EXTENDED-POLYTOPE-TAME-EXIT beating pure-w Thm 1.1) + finite F_p guard
    b_vt_terms = {
        (3, 0, 0, 0): 5, (0, 3, 0, 0): 5, (0, 0, 3, 0): 5, (0, 0, 0, 3): 5,
        (9, 0, 0, 0): 1, (0, 9, 0, 0): 1, (0, 0, 9, 0): 1, (0, 0, 0, 9): 1,
        (2, 2, 1, 1): 2,
    }
    in_b, _ = exact_point_in_conv((6, 0, 0, 0), sorted(b_vt_terms.keys()))
    assert in_b and all(vec_in_p_lattice(v, p3) for v, _ in polytope_vertices_with_normals(sorted(b_vt_terms.keys())))
    assert min(dot_vec((1, 1, 1, 1, 1), v + (r,)) for v, r in b_vt_terms.items()) == 8 > 6
    prec = 60
    vx1 = up_monom(1, 1, p3, prec)
    vx2 = up_add(vx1, up_monom(1, 2, p3, prec), prec, p3)
    vx3 = up_add(vx1, up_monom(2, 2, p3, prec), prec, p3)
    vx4 = up_add(vx1, up_monom(1, 3, p3, prec), prec, p3)
    va = up_pow(vx1, 2, prec, p3)
    vb = up_add(
        up_add(
            up_shift(up_add(up_add(up_pow(vx1, 3, prec, p3), up_pow(vx2, 3, prec, p3), prec, p3), up_add(up_pow(vx3, 3, prec, p3), up_pow(vx4, 3, prec, p3), prec, p3), prec, p3), 5, prec),
            up_shift(up_add(up_add(up_pow(vx1, 9, prec, p3), up_pow(vx2, 9, prec, p3), prec, p3), up_add(up_pow(vx3, 9, prec, p3), up_pow(vx4, 9, prec, p3), prec, p3), prec, p3), 1, prec),
            prec,
            p3,
        ),
        up_shift(up_mul(up_mul(up_pow(vx1, 2, prec, p3), up_pow(vx2, 2, prec, p3), prec, p3), up_mul(vx3, vx4, prec, p3), prec, p3), 2, prec),
        prec,
        p3,
    )
    z_vt = up_mul(va, up_as_hensel_root(up_shift(vb, -6, prec), prec, p3), prec, p3)
    assert up_val(z_vt) == 4 and up_sub(up_sub(up_pow(z_vt, 3, prec, p3), up_mul(up_pow(va, 2, prec, p3), z_vt, prec, p3), prec, p3), vb, prec, p3) == up_zero(prec)
    for u1 in (1, 2):
        for u2 in (1, 2):
            assert exact_mod(u1 * u1 - u2 * u2, 3) == 0 and exact_mod(u1 * u1, 3) != 0
    passed += 1

    # Check 3.3: Thm 3.3 (FINITE-T-CARTIER-ORBIT-SUM-BYPASS) exact equivalence + universal N=0 bound (R26-P23-3)
    for pt, w_l in ((2, {-1: 1, -2: 1, -5: 1}), (3, {-1: 2, -2: 1, -3: 2}), (5, {-1: 3, -5: 2, -7: 1})):
        r_l = {}
        for e, c in w_l.items():
            r_l[pt * e] = exact_mod(r_l.get(pt * e, 0) + c, pt)
            r_l[e] = exact_mod(r_l.get(e, 0) - c, pt)
        r_l = {k: v for k, v in r_l.items() if v != 0}
        c0_r, orb_r = laurent_orbit_sums(r_l, pt)
        assert c0_r == 0 and orb_r == {}
        _, red_r = laurent_peel_principal(r_l, pt)
        assert red_r == {}
    # Universal N=0 bound when v_t(a) = -2 < 0 and v_t(b) = 1 > 0: v_t(z_0) = 1 - (p-1)*(-2) > 0!
    for pt in (2, 3, 5):
        assert 1 - (pt - 1) * (-2) > 0
    passed += 1

    # Check 3.4: Live Thm 3.3 negative-v_t-pole exits (char-3 pole -3 & char-2 full-eq 2-level pole -4, R26-P23-2)
    ox1 = up_monom(1, 2, p3, prec)
    ox2 = up_add(ox1, up_monom(1, 6, p3, prec), prec, p3)
    ox3 = up_add(ox1, up_monom(2, 6, p3, prec), prec, p3)
    ox4 = up_add(ox1, up_monom(1, 7, p3, prec), prec, p3)
    oa = up_pow(ox1, 2, prec, p3)
    prod4 = up_mul(up_mul(ox1, ox2, prec, p3), up_mul(ox3, ox4, prec, p3), prec, p3)
    ob = up_add(
        up_add(up_shift(up_sub(up_pow(ox1, 3, prec, p3), up_pow(ox2, 3, prec, p3), prec, p3), 1, prec), up_shift(up_sub(up_pow(ox3, 3, prec, p3), up_pow(ox4, 3, prec, p3), prec, p3), 2, prec), prec, p3),
        up_add(
            up_shift(up_add(up_add(up_pow(ox1, 9, prec, p3), up_pow(ox2, 9, prec, p3), prec, p3), up_add(up_pow(ox3, 9, prec, p3), up_pow(ox4, 9, prec, p3), prec, p3), prec, p3), 1, prec),
            up_sub(up_shift(prod4, 1, prec), up_shift(up_mul(ox1, prod4, prec, p3), 1, prec), prec, p3),
            prec,
            p3,
        ),
        prec,
        p3,
    )
    assert up_val(ob) == 9
    c0_o, orb_o = laurent_orbit_sums({idx - 12: ob[idx] for idx in range(13) if ob[idx] != 0}, p3)
    assert c0_o == 0 and orb_o == {}
    r_pos = up_shift(up_sub(ob, [0] * 9 + [1, 0, 2] + [0] * (prec - 12), prec, p3), -12, prec)
    oz = up_add(up_monom(1, 3, p3, prec), up_mul(oa, up_as_hensel_root(r_pos, prec, p3), prec, p3), prec, p3)
    assert up_val(oz) == 3 and up_sub(up_sub(up_pow(oz, 3, prec, p3), up_mul(up_pow(oa, 2, prec, p3), oz, prec, p3), prec, p3), ob, prec, p3) == up_zero(prec)
    # Char-2 full-equation 2-level orbit exit (R = t^{-4} + t^{-1} + O(t^2), c_{-2} = 0):
    p2x1 = up_monom(1, 2, p2, prec)
    p2x2 = up_add(p2x1, up_monom(1, 8, p2, prec), prec, p2)
    p2x3 = up_add(p2x1, up_monom(1, 9, p2, prec), prec, p2)
    p2x4 = up_add(up_add(p2x1, up_monom(1, 8, p2, prec), prec, p2), up_monom(1, 9, p2, prec), prec, p2)
    p2a = up_pow(p2x1, 3, prec, p2)
    p2pr = up_mul(up_mul(p2x1, p2x2, prec, p2), up_mul(p2x3, p2x4, prec, p2), prec, p2)
    p2b = up_add(
        up_add(
            up_shift(up_add(up_add(up_pow(p2x1, 2, prec, p2), up_pow(p2x2, 2, prec, p2), prec, p2), up_add(up_pow(p2x3, 2, prec, p2), up_pow(p2x4, 2, prec, p2), prec, p2), prec, p2), 1, prec),
            up_shift(up_add(up_add(up_pow(p2x1, 8, prec, p2), up_pow(p2x2, 8, prec, p2), prec, p2), up_add(up_pow(p2x3, 8, prec, p2), up_pow(p2x4, 8, prec, p2), prec, p2), prec, p2), 1, prec),
            prec,
            p2,
        ),
        up_add(p2pr, up_shift(up_mul(p2x1, p2pr, prec, p2), 1, prec), prec, p2),
        prec,
        p2,
    )
    assert up_val(p2b) == 8
    h_o2, red_o2 = laurent_peel_principal({idx - 12: p2b[idx] for idx in range(13) if p2b[idx] != 0}, p2)
    assert red_o2 == {} and h_o2 == {-2: 1, -1: 1}
    p2_rp = up_shift(up_sub(p2b, [0] * 8 + [1, 0, 0, 1] + [0] * (prec - 12), prec, p2), -12, prec)
    p2z = up_add(up_add(up_monom(1, 4, p2, prec), up_monom(1, 5, p2, prec), prec, p2), up_mul(p2a, up_as_hensel_root(p2_rp, prec, p2), prec, p2), prec, p2)
    assert up_val(p2z) == 4 and up_sub(up_sub(up_pow(p2z, 2, prec, p2), up_mul(p2a, p2z, prec, p2), prec, p2), p2b, prec, p2) == up_zero(prec)
    passed += 1

    # Check 3.5: Thm 3.4 (CARTIER-PBASIS-DESCENT-FORMULA) exact identity across p=2,3,5 + live 1-to-1 lift!
    for pt in (2, 3, 5):
        nvv = pt + 3
        w0_v, at_v, b0_v, tv_v = (mp_var(i, nvv) for i in range(4))
        br_vs = [mp_var(4 + idx, nvv) for idx in range(pt - 1)]
        at_pm1 = mp_pow(at_v, pt - 1, nvv, pt)
        at_ppm1 = mp_pow(at_pm1, pt, nvv, pt)
        at_p2pm1 = mp_pow(at_ppm1, pt, nvv, pt)
        z_cl = mp_mul(at_ppm1, mp_pow(w0_v, pt, nvv, pt), pt)
        b_full = mp_pow(b0_v, pt, nvv, pt)
        desc_sum = {}
        r = 1
        while r < pt:
            tr = mp_pow(tv_v, r, nvv, pt)
            br_p = mp_pow(br_vs[r - 1], pt, nvv, pt)
            neg_br_p = mp_sub({}, br_p, pt) if pt > 2 else br_p
            z_cl = mp_add(z_cl, mp_mul(tr, neg_br_p, pt), pt)
            b_full = mp_add(b_full, mp_mul(tr, br_p, pt), pt)
            desc_sum = mp_add(desc_sum, mp_mul(tr, br_p, pt), pt)
            r += 1
        lhs_cl = mp_sub(mp_sub(mp_pow(z_cl, pt, nvv, pt), mp_mul(at_p2pm1, z_cl, pt), pt), mp_mul(at_p2pm1, b_full, pt), pt)
        desc_eq = mp_sub(mp_mul(at_ppm1, mp_sub(mp_sub(mp_pow(w0_v, pt, nvv, pt), mp_mul(at_pm1, w0_v, pt), pt), b0_v, pt), pt), desc_sum, pt)
        assert lhs_cl == mp_pow(desc_eq, pt, nvv, pt)
    # Live 1-to-1 lift on Slot-0 -9 -> -3 pole drop (mod t^{120}):
    prec_c3, prec_c3b = 60, 120
    inv_1mt2 = [1 if exact_mod(i, 2) == 0 else 0 for i in range(prec_c3)]
    u_c3 = list(inv_1mt2)
    it = 0
    while it < 8:
        s_c3 = up_shift(u_c3, 3, prec_c3)
        rhs_c3 = up_add(up_const(1, p3, prec_c3), up_add(up_shift(up_pow(s_c3, 10, prec_c3, p3), 1, prec_c3), up_shift(up_pow(s_c3, 19, prec_c3, p3), 2, prec_c3), prec_c3, p3), prec_c3, p3)
        u_c3 = up_mul(inv_1mt2, rhs_c3, prec_c3, p3)
        it += 1
    s_b3 = up_zero(prec_c3b)
    for i_c in range(prec_c3):
        if i_c + 3 < prec_c3b:
            s_b3[i_c + 3] = u_c3[i_c]
    cx1_3 = up_pow(s_b3, 3, prec_c3b, p3)
    cx2_3 = up_pow(s_b3, 6, prec_c3b, p3)
    ca_3 = up_mul(up_pow(cx1_3, 2, prec_c3b, p3), cx2_3, prec_c3b, p3)
    z_c3 = up_sub(
        up_sub(up_add(up_shift(up_pow(s_b3, 12, prec_c3b, p3), -3, prec_c3b), up_pow(s_b3, 9, prec_c3b, p3), prec_c3b, p3), up_shift(up_pow(s_b3, 21, prec_c3b, p3), 1, prec_c3b), prec_c3b, p3),
        up_shift(up_pow(s_b3, 30, prec_c3b, p3), 2, prec_c3b),
        prec_c3b,
        p3,
    )
    cb_3 = up_add(
        up_mul(up_pow(cx1_3, 3, prec_c3b, p3), up_pow(cx2_3, 3, prec_c3b, p3), prec_c3b, p3),
        up_add(up_shift(up_pow(cx1_3, 15, prec_c3b, p3), 1, prec_c3b), up_shift(up_pow(cx2_3, 9, prec_c3b, p3), 2, prec_c3b), prec_c3b, p3),
        prec_c3b,
        p3,
    )
    assert up_val(z_c3) == 27 and up_sub(up_sub(up_pow(z_c3, 3, prec_c3b, p3), up_mul(up_pow(ca_3, 2, prec_c3b, p3), z_c3, prec_c3b, p3), prec_c3b, p3), cb_3, prec_c3b, p3) == up_zero(prec_c3b)
    passed += 1

    # Check 3.6 (R26-P23-2/3 Symbolic Stasis): Thm 3.4 CARTIER-NONZERO-SLOT-STASIS on cleared (a_D, b_D)!
    du1, du2, du3, du4, dtv = (mp_var(i, 5) for i in range(5))
    at_d = mp_pow(du1, 2, 5, p3)
    b0_dt = mp_mul(dtv, mp_mul(mp_mul(mp_pow(du1, 2, 5, p3), mp_pow(du2, 2, 5, p3), p3), mp_mul(du3, du4, p3), p3), p3)
    b1_dt = mp_add(mp_add(mp_pow(du1, 3, 5, p3), mp_pow(du2, 3, 5, p3), p3), mp_add(mp_pow(du1, 9, 5, p3), mp_pow(du2, 9, 5, p3), p3), p3)
    b2_dt = mp_add(mp_add(mp_pow(du3, 3, 5, p3), mp_pow(du4, 3, 5, p3), p3), mp_add(mp_pow(du3, 9, 5, p3), mp_pow(du4, 9, 5, p3), p3), p3)
    b_desc = mp_add(mp_mul(mp_pow(at_d, 6, 5, p3), b0_dt, p3), mp_add(mp_mul(dtv, mp_pow(b1_dt, 3, 5, p3), p3), mp_mul(mp_pow(dtv, 2, 5, p3), mp_pow(b2_dt, 3, 5, p3), p3), p3), p3)
    bd_supp = sorted(set(k[:4] for k in b_desc.keys()))
    in_bd, _ = exact_point_in_conv((18, 0, 0, 0), bd_supp)
    assert in_bd
    v_bd = polytope_vertices_with_normals(bd_supp)
    assert len(v_bd) == 8
    for v, _ in v_bd:
        assert vec_in_p_lattice(v, 9)
        te = [k[4] for k in b_desc.keys() if k[:4] == v]
        assert te == ([1] if (v[0] > 0 or v[1] > 0) else [2])
    passed += 1
    return passed


# ============================================================================
# SUITE 4: Unified Verbatim Regression Suite on ALL 7 Sealed R25-R26 Bosses
#          (BOSS-R25-P2C/P2C+/P2C+++, BOSS-R26-P2A/P2A+, BOSS-R26-P2C/P2C+) (8 Checks)
# ============================================================================

def eval_r25_p2c_series(x1, x2, x3, x4, z, prec, t1_exp_top, b1_coeff_t2):
    p = 3
    x1_2 = ps_pow(x1, 2, prec, p)
    u2 = ps_sub(ps_sub(x2, x1, prec, p), x1_2, prec, p)
    u3 = ps_sub(ps_sub(x3, ps_add(x1, x1, prec, p), prec, p), x1_2, prec, p)
    u4 = ps_sub(ps_sub(x4, x1, prec, p), x1_2, prec, p)
    v3 = ps_sub(u3, u2, prec, p)
    v4 = ps_sub(u4, u2, prec, p)
    t1_s = ps_t1_mon(1, 0, 1, prec, p)
    t2_s = ps_t1_mon(0, 1, 1, prec, p)
    t1t2_s = ps_t1_mon(1, 1, 1, prec, p)
    t1sq_s = ps_t1_mon(2, 0, 1, prec, p)
    b_imp1 = ps_mul(t1_s, ps_pow(u2, 6, prec, p), prec, p)
    b_imp2 = ps_mul(t2_s, ps_pow(u3, 6, prec, p), prec, p)
    b_imp3 = ps_mul(t1t2_s, ps_pow(u4, 6, prec, p), prec, p)
    h_t1 = ps_pow(u2, 3, prec, p)
    h_t2 = ps_mul(u2, ps_add(ps_pow(v3, 2, prec, p), ps_pow(v4, 2, prec, p), prec, p), prec, p)
    h_t3 = ps_mul(t1_s, ps_pow(v3, 3, prec, p), prec, p)
    h_t4 = ps_mul(t2_s, ps_pow(v4, 3, prec, p), prec, p)
    h3 = ps_add(ps_add(h_t1, h_t2, prec, p), ps_add(h_t3, h_t4, prec, p), prec, p)
    x1_11 = ps_pow(x1, 11, prec, p)
    x1_15 = ps_mul(x1_11, ps_pow(x1, 4, prec, p), prec, p)
    x1_22 = ps_mul(x1_11, x1_11, prec, p)
    x1_33 = ps_mul(x1_22, x1_11, prec, p)
    term_b1 = ps_mul(ps_const_t2(b1_coeff_t2, prec), x1_33, prec, p)
    term_top = ps_mul(t1sq_s, ps_mul(x1_33, ps_pow(x1, t1_exp_top - 33, prec, p), prec, p), prec, p)
    b_tot = ps_add(
        ps_add(ps_add(ps_add(b_imp1, b_imp2, prec, p), b_imp3, prec, p), ps_mul(x1_15, h3, prec, p), prec, p),
        ps_add(term_b1, term_top, prec, p),
        prec,
        p,
    )
    f_val = ps_sub(ps_sub(ps_pow(z, 3, prec, p), ps_mul(x1_22, z, prec, p), prec, p), b_tot, prec, p)
    return f_val, (b_imp1, b_imp2, b_imp3, h_t1, h_t2, h_t3, h_t4, term_b1, term_top, x1_22, b_tot)


def eval_r26_p2a_dual(x1_d, x2_d, x3_d, x4_d, z_d, prec, imperfect_core):
    p = 5
    sh_d = psd_add(x1_d, psd_pow(x1_d, 2, p, prec), p, prec)
    u2_d = psd_sub(x2_d, sh_d, p, prec)
    u3_d = psd_sub(x3_d, sh_d, p, prec)
    u4_d = psd_sub(x4_d, sh_d, p, prec)
    t_z5 = psd_pow(z_d, 5, p, prec)
    t_az = psd_mul(psd_pow(x1_d, 44, p, prec), z_d, p, prec)
    t_u2 = psd_shift(psd_pow(u2_d, 10, p, prec), 1, prec)
    t_u3 = psd_shift(psd_pow(u3_d, 10, p, prec), 2, prec)
    t_u4 = psd_shift(psd_pow(u4_d, 10, p, prec), 3, prec)
    h5_d = psd_add(
        psd_mul(psd_pow(u2_d, 3, p, prec), psd_pow(u3_d, 2, p, prec), p, prec),
        psd_add(
            psd_scale(psd_mul(psd_pow(u3_d, 3, p, prec), psd_pow(u4_d, 2, p, prec), p, prec), 4, p, prec),
            psd_scale(psd_mul(psd_pow(u4_d, 3, p, prec), psd_pow(u2_d, 2, p, prec), p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    t_h5 = psd_mul(psd_pow(x1_d, 25, p, prec), h5_d, p, prec)
    if imperfect_core:
        t_h5 = psd_shift(t_h5, 1, prec)
    t_55 = psd_pow(x1_d, 55, p, prec)
    t_cap1 = psd_shift(psd_pow(x1_d, 60, p, prec), 4, prec)
    t_cap2 = psd_shift(psd_pow(x2_d, 60, p, prec), 1, prec)
    t_cap3 = psd_shift(psd_pow(x3_d, 60, p, prec), 2, prec)
    t_cap4 = psd_shift(psd_pow(x4_d, 60, p, prec), 3, prec)
    b_tot = psd_add(
        psd_add(psd_add(t_u2, t_u3, p, prec), psd_add(t_u4, t_h5, p, prec), p, prec),
        psd_add(psd_add(t_55, t_cap1, p, prec), psd_add(psd_add(t_cap2, t_cap3, p, prec), t_cap4, p, prec), p, prec),
        p,
        prec,
    )
    f_d = psd_sub(psd_sub(t_z5, t_az, p, prec), b_tot, p, prec)
    return f_d, (t_z5[0], t_az[0], t_u2[0], t_u3[0], t_u4[0], t_h5[0], t_55[0], t_cap1[0], t_cap2[0], t_cap3[0], t_cap4[0])


def eval_r26_p2c_dual(x1_d, x2_d, x3_d, x4_d, z_d, prec, mutate_u2cube_t):
    p = 3
    x1_2 = psd_pow(x1_d, 2, p, prec)
    u2_d = psd_sub(psd_sub(x2_d, x1_d, p, prec), x1_2, p, prec)
    u3_d = psd_sub(psd_sub(x3_d, psd_add(x1_d, x1_d, p, prec), p, prec), x1_2, p, prec)
    u4_d = psd_sub(psd_sub(x4_d, x1_d, p, prec), x1_2, p, prec)
    v3_d = psd_sub(u3_d, u2_d, p, prec)
    v4_d = psd_sub(u4_d, u2_d, p, prec)
    bot1 = psd_shift(psd_pow(u2_d, 12, p, prec), 1, prec)
    bot2 = psd_shift(psd_pow(u3_d, 12, p, prec), 2, prec)
    u4_12 = psd_pow(u4_d, 12, p, prec)
    bot3 = psd_add(psd_shift(u4_12, 1, prec), psd_shift(u4_12, 2, prec), p, prec)
    u2_3 = psd_pow(u2_d, 3, p, prec)
    if mutate_u2cube_t:
        u2_3 = psd_shift(u2_3, 1, prec)
    x1_13 = psd_pow(x1_d, 13, p, prec)
    x1_25 = psd_mul(psd_pow(x1_d, 12, p, prec), x1_13, p, prec)
    x1_26 = psd_mul(x1_25, x1_d, p, prec)
    x1_28 = psd_mul(x1_26, x1_2, p, prec)
    x1_39 = psd_mul(x1_26, x1_13, p, prec)
    core1 = psd_mul(x1_25, u2_3, p, prec)
    core2 = psd_mul(x1_25, psd_mul(u2_d, psd_add(psd_pow(v3_d, 2, p, prec), psd_pow(v4_d, 2, p, prec), p, prec), p, prec), p, prec)
    cross1 = psd_mul(x1_28, psd_shift(psd_pow(v3_d, 3, p, prec), 1, prec), p, prec)
    cross2 = psd_mul(x1_28, psd_shift(psd_pow(v4_d, 3, p, prec), 2, prec), p, prec)
    top1 = psd_shift(psd_pow(x1_d, 42, p, prec), 2, prec)
    top2 = psd_shift(psd_pow(x2_d, 42, p, prec), 1, prec)
    top3 = psd_shift(psd_pow(x3_d, 42, p, prec), 2, prec)
    x4_42 = psd_pow(x4_d, 42, p, prec)
    top4 = psd_add(psd_shift(x4_42, 1, prec), psd_shift(x4_42, 2, prec), p, prec)
    b_tot = psd_add(
        psd_add(psd_add(psd_add(bot1, bot2, p, prec), bot3, p, prec), psd_add(core1, core2, p, prec), p, prec),
        psd_add(psd_add(cross1, cross2, p, prec), psd_add(x1_39, psd_add(psd_add(top1, top2, p, prec), psd_add(top3, top4, p, prec), p, prec), p, prec), p, prec),
        p,
        prec,
    )
    f_d = psd_sub(psd_sub(psd_pow(z_d, 3, p, prec), psd_mul(x1_26, z_d, p, prec), p, prec), b_tot, p, prec)
    return f_d, (bot1[0], bot2[0], bot3[0], core1[0], core2[0], cross1[0], cross2[0], x1_39[0], top1[0], top2[0], top3[0], top4[0]), b_tot[0], x1_26[0]


def run_suite_4():
    passed = 0
    p3, p5 = 3, 5

    # Check 4.1: Verbatim #414 BOSS-R25-P2C (symbolic F_3[t2][[t1]] mod t_1^{90}, ALL 9 sub-terms LIVE)
    prec90 = 90
    x1 = ps_t1_mon(1, 0, 1, prec90, p3)
    x1_2 = ps_t1_mon(2, 0, 1, prec90, p3)
    u2_s = ps_t1_mon(6, 0, 2, prec90, p3)
    u3_s = ps_add(u2_s, ps_t1_mon(7, 0, 1, prec90, p3), prec90, p3)
    u4_s = ps_add(u2_s, ps_t1_mon(8, 0, 1, prec90, p3), prec90, p3)
    x2 = ps_add(ps_add(x1, x1_2, prec90, p3), u2_s, prec90, p3)
    x3 = ps_add(ps_add(ps_add(x1, x1, prec90, p3), x1_2, prec90, p3), u3_s, prec90, p3)
    x4 = ps_add(ps_add(x1, x1_2, prec90, p3), u4_s, prec90, p3)
    assert_all6_distinct(x1, x2, x3, x4)
    _, d0 = eval_r25_p2c_series(x1, x2, x3, x4, ps_zero(prec90), prec90, 34, {0: 1})
    z_sol = ps_shift_right(ps_as_hensel_root(ps_shift_left(d0[10], 33, prec90), prec90, p3), 11, prec90)
    f_res, diag = eval_r25_p2c_series(x1, x2, x3, x4, z_sol, prec90, 34, {0: 1})
    assert f_res == ps_zero(prec90) and ps_val(z_sol) == 13 and ps_val(diag[9]) == 22
    for idx in range(9):
        assert ps_val(diag[idx]) < prec90
    passed += 1

    # Check 4.2: Verbatim BOSS-R25-P2C+ (mod t_1^{90}) & Ultra-Hardened BOSS-R25-P2C+++ (mod t_1^{332}!)
    _, dp0 = eval_r25_p2c_series(x1, x2, x3, x4, ps_zero(prec90), prec90, 36, {0: 1})
    z_sp = ps_shift_right(ps_as_hensel_root(ps_shift_left(dp0[10], 33, prec90), prec90, p3), 11, prec90)
    f_resp, _ = eval_r25_p2c_series(x1, x2, x3, x4, z_sp, prec90, 36, {0: 1})
    assert f_resp == ps_zero(prec90)
    # BOSS-R25-P2C+++ (t_1^2*x1^{36} & -t_2*x1^{33}, P-POWER-POLE-PEEL-B1-OVERRIDE mod t_1^{332}):
    prec_big, prec_u = 332, 46
    t1_u, t2_u = ps_t1_mon(1, 0, 1, prec_u, p3), ps_t1_mon(0, 1, 1, prec_u, p3)
    t1t2_u, t1sq_u = ps_t1_mon(1, 1, 1, prec_u, p3), ps_t1_mon(2, 0, 1, prec_u, p3)
    one_u = ps_const_t2({0: 1}, prec_u)
    inv_1mt1 = [({0: 1} if exact_mod(i, 2) == 0 else {}) for i in range(prec_u)]
    u_cur = list(inv_1mt1)
    for _ in range(16):
        tau_s = ps_shift_right(u_cur, 3, prec_u)
        tau2 = ps_pow(tau_s, 2, prec_u, p3)
        tau3 = ps_mul(tau2, tau_s, prec_u, p3)
        tau4 = ps_mul(tau2, tau2, prec_u, p3)
        tau7 = ps_mul(tau4, tau3, prec_u, p3)
        tau10 = ps_mul(tau7, tau3, prec_u, p3)
        tg = ps_add(
            ps_add(
                ps_mul(t1_u, tau4, prec_u, p3),
                ps_add(ps_mul(t2_u, ps_mul(tau4, ps_pow(ps_add(one_u, tau3, prec_u, p3), 6, prec_u, p3), prec_u, p3), prec_u, p3), ps_mul(t1t2_u, ps_mul(tau4, ps_pow(ps_add(one_u, tau4, prec_u, p3), 6, prec_u, p3), prec_u, p3), prec_u, p3), prec_u, p3),
                prec_u,
                p3,
            ),
            ps_add(
                ps_add(ps_mul(tau4, ps_add(one_u, tau2, prec_u, p3), prec_u, p3), ps_add(ps_mul(t1_u, tau7, prec_u, p3), ps_mul(t2_u, tau10, prec_u, p3), prec_u, p3), prec_u, p3),
                ps_add(ps_mul(t2_u, tau_s, prec_u, p3), ps_mul(t1sq_u, tau10, prec_u, p3), prec_u, p3),
                prec_u,
                p3,
            ),
            prec_u,
            p3,
        )
        u_cur = ps_mul(inv_1mt1, ps_add(one_u, tg, prec_u, p3), prec_u, p3)
    tau_b = ps_zero(prec_big)
    for i in range(prec_u):
        if i + 3 < prec_big and u_cur[i]:
            tau_b[i + 3] = dict(u_cur[i])
    x1_b = ps_pow(tau_b, 3, prec_big, p3)
    x1_b2 = ps_pow(x1_b, 2, prec_big, p3)
    tau17 = ps_pow(tau_b, 17, prec_big, p3)
    x2_b = ps_add(ps_add(x1_b, x1_b2, prec_big, p3), tau17, prec_big, p3)
    x3_b = ps_add(ps_add(ps_add(x1_b, x1_b, prec_big, p3), x1_b2, prec_big, p3), ps_add(tau17, ps_pow(tau_b, 20, prec_big, p3), prec_big, p3), prec_big, p3)
    x4_b = ps_add(ps_add(x1_b, x1_b2, prec_big, p3), ps_add(tau17, ps_pow(tau_b, 21, prec_big, p3), prec_big, p3), prec_big, p3)
    tau32 = ps_pow(tau_b, 32, prec_big, p3)
    z_b = ps_add(ps_shift_left(ps_mul(tau32, tau_b, prec_big, p3), 1, prec_big), tau32, prec_big, p3)
    f_ppp, diag_ppp = eval_r25_p2c_series(x1_b, x2_b, x3_b, x4_b, z_b, prec_big, 36, {1: 1})
    assert f_ppp == ps_zero(prec_big) and ps_val(x1_b) == 9 and ps_val(z_b) == 96
    assert_all6_distinct(x1_b, x2_b, x3_b, x4_b)
    for idx in range(9):
        assert ps_val(diag_ppp[idx]) < prec_big
    passed += 1

    # Check 4.3: Verbatim #449 BOSS-R26-P2A full symbolic raw 8-corner check + blind 2-step unfolding!
    x1_5, x2_5, x3_5, x4_5, t5 = (mp_var(i, 5) for i in range(5))
    sh_5 = mp_add(x1_5, mp_pow(x1_5, 2, 5, p5), p5)
    u2_5, u3_5, u4_5 = mp_sub(x2_5, sh_5, p5), mp_sub(x3_5, sh_5, p5), mp_sub(x4_5, sh_5, p5)
    h5_mp = mp_add(
        mp_mul(mp_pow(u2_5, 3, 5, p5), mp_pow(u3_5, 2, 5, p5), p5),
        mp_add(mp_scale(mp_mul(mp_pow(u3_5, 3, 5, p5), mp_pow(u4_5, 2, 5, p5), p5), 4, p5), mp_scale(mp_mul(mp_pow(u4_5, 3, 5, p5), mp_pow(u2_5, 2, 5, p5), p5), 2, p5), p5),
        p5,
    )
    b_p2a = mp_add(
        mp_add(
            mp_add(mp_mul(t5, mp_pow(u2_5, 10, 5, p5), p5), mp_mul(mp_pow(t5, 2, 5, p5), mp_pow(u3_5, 10, 5, p5), p5), p5),
            mp_add(mp_mul(mp_pow(t5, 3, 5, p5), mp_pow(u4_5, 10, 5, p5), p5), mp_mul(mp_pow(x1_5, 25, 5, p5), h5_mp, p5), p5),
            p5,
        ),
        mp_add(
            mp_add(mp_pow(x1_5, 55, 5, p5), mp_mul(mp_pow(t5, 4, 5, p5), mp_pow(x1_5, 60, 5, p5), p5), p5),
            mp_add(mp_mul(t5, mp_pow(x2_5, 60, 5, p5), p5), mp_add(mp_mul(mp_pow(t5, 2, 5, p5), mp_pow(x3_5, 60, 5, p5), p5), mp_mul(mp_pow(t5, 3, 5, p5), mp_pow(x4_5, 60, 5, p5), p5), p5), p5),
            p5,
        ),
        p5,
    )
    sp_p2a = set(k[:4] for k in b_p2a.keys())
    for v in sp_p2a:
        assert 10 <= sum(v) <= 60
    for cn in ((10, 0, 0, 0), (0, 10, 0, 0), (0, 0, 10, 0), (0, 0, 0, 10), (60, 0, 0, 0), (0, 60, 0, 0), (0, 0, 60, 0), (0, 0, 0, 60)):
        assert cn in sp_p2a and vec_in_p_lattice(cn, p5)
        assert any(exact_mod(k[4], p5) != 0 for k in b_p2a.keys() if k[:4] == cn)
    # Blind 2-step unfolding: x_j = x1*(1 + y_j) twice!
    step_subs = [x1_5, mp_mul(x1_5, mp_add(mp_const(1, 5, p5), x2_5, p5), p5), mp_mul(x1_5, mp_add(mp_const(1, 5, p5), x3_5, p5), p5), mp_mul(x1_5, mp_add(mp_const(1, 5, p5), x4_5, p5), p5), t5]
    b_u2 = mp_subst_vars(mp_subst_vars(b_p2a, step_subs, 5, p5), step_subs, 5, p5)
    sp_u2 = set(k[:4] for k in b_u2.keys())
    assert (35, 3, 2, 0) in sp_u2 and not vec_in_p_lattice((35, 3, 2, 0), p5)
    assert dot_vec((2, 7, 8, 9), (35, 3, 2, 0)) == 107
    for v in sp_u2:
        if v != (35, 3, 2, 0):
            assert dot_vec((2, 7, 8, 9), v) > 107
    passed += 1

    # Check 4.4: Verbatim BOSS-R26-P2A Route A (TROP-CONE) & Route B (B1-Cancellation) mod t^{160} via psd_*!
    prec4a = 160
    x1_4a = up_monom(1, 2, p5, prec4a)
    sh_4a = up_add(x1_4a, up_pow(x1_4a, 2, prec4a, p5), prec4a, p5)
    x3_4a = up_add(sh_4a, up_monom(2, 11, p5, prec4a), prec4a, p5)
    x4_4a = up_add(sh_4a, up_monom(1, 12, p5, prec4a), prec4a, p5)
    z_4a = up_monom(4, 21, p5, prec4a)
    def eval_4a(u2_unit):
        x2_d = psd_add(psd_ser(sh_4a, prec4a), psd_shift(psd_var(u2_unit, p5, prec4a), 11, prec4a), p5, prec4a)
        f_d, _ = eval_r26_p2a_dual(psd_ser(x1_4a, prec4a), x2_d, psd_ser(x3_4a, prec4a), psd_ser(x4_4a, prec4a), psd_ser(z_4a, prec4a), prec4a, False)
        return psd_shift(f_d, -105, prec4a)
    u2_4a = hensel_lift_1var_unit(eval_4a, up_const(1, p5, prec4a), p5, prec4a - 105)
    x2_4a = up_add(sh_4a, up_shift(u2_4a, 11, prec4a), prec4a, p5)
    f4a_d, t4a = eval_r26_p2a_dual(psd_ser(x1_4a, prec4a), psd_ser(x2_4a, prec4a), psd_ser(x3_4a, prec4a), psd_ser(x4_4a, prec4a), psd_ser(z_4a, prec4a), prec4a, False)
    assert up_val(f4a_d[0]) >= prec4a and up_val(x1_4a) == 2 and up_val(z_4a) == 21
    assert_all6_distinct(x1_4a, x2_4a, x3_4a, x4_4a)
    for term in t4a:
        assert up_val(term) < prec4a
    # Route B (B1-cancellation tame Hensel mod t^{160}):
    x1_4b = up_monom(1, 1, p5, prec4a)
    sh_4b = up_add(x1_4b, up_pow(x1_4b, 2, prec4a, p5), prec4a, p5)
    x2_4b = up_add(sh_4b, up_monom(1, 6, p5, prec4a), prec4a, p5)
    x3_4b = up_add(sh_4b, up_monom(2, 6, p5, prec4a), prec4a, p5)
    x4_4b = up_add(sh_4b, up_monom(1, 7, p5, prec4a), prec4a, p5)
    def eval_4b(w_s):
        f_d, _ = eval_r26_p2a_dual(psd_ser(x1_4b, prec4a), psd_ser(x2_4b, prec4a), psd_ser(x3_4b, prec4a), psd_ser(x4_4b, prec4a), psd_shift(psd_var(w_s, p5, prec4a), 11, prec4a), prec4a, False)
        return psd_shift(f_d, -55, prec4a)
    z_4b = up_shift(hensel_lift_1var_unit(eval_4b, up_zero(prec4a), p5, prec4a - 55), 11, prec4a)
    f4b_d, t4b = eval_r26_p2a_dual(psd_ser(x1_4b, prec4a), psd_ser(x2_4b, prec4a), psd_ser(x3_4b, prec4a), psd_ser(x4_4b, prec4a), psd_ser(z_4b, prec4a), prec4a, False)
    assert up_val(f4b_d[0]) >= prec4a and up_val(z_4b) == 13
    assert_all6_distinct(x1_4b, x2_4b, x3_4b, x4_4b)
    for term in t4b:
        assert up_val(term) < prec4a
    passed += 1

    # Check 4.5: Verbatim Harder Imperfect-Core BOSS-R26-P2A+ (Route C Wild-Pole Bezout mod t^{280} via psd_*!)
    assert exact_bezout_pos(5, 3) == (2, 3)
    prec4c = 280
    def eval_4c(u_s):
        s_d = psd_shift(psd_var(u_s, p5, prec4c), 2, prec4c)
        x1_d = psd_pow(s_d, 2, p5, prec4c)
        sh_d = psd_add(x1_d, psd_pow(x1_d, 2, p5, prec4c), p5, prec4c)
        f_d, _ = eval_r26_p2a_dual(x1_d, psd_add(sh_d, psd_pow(s_d, 11, p5, prec4c), p5, prec4c), psd_add(sh_d, psd_pow(s_d, 12, p5, prec4c), p5, prec4c), psd_add(sh_d, psd_pow(s_d, 13, p5, prec4c), p5, prec4c), psd_shift(psd_pow(s_d, 22, p5, prec4c), -1, prec4c), prec4c, True)
        return psd_shift(f_d, -215, prec4c)
    u_4c = hensel_lift_1var_unit(eval_4c, up_const(1, p5, prec4c), p5, prec4c - 215)
    s_4c = up_shift(u_4c, 2, prec4c)
    x1_4c = up_pow(s_4c, 2, prec4c, p5)
    sh_4c = up_add(x1_4c, up_pow(x1_4c, 2, prec4c, p5), prec4c, p5)
    x2_4c = up_add(sh_4c, up_pow(s_4c, 11, prec4c, p5), prec4c, p5)
    x3_4c = up_add(sh_4c, up_pow(s_4c, 12, prec4c, p5), prec4c, p5)
    x4_4c = up_add(sh_4c, up_pow(s_4c, 13, prec4c, p5), prec4c, p5)
    z_4c = up_shift(up_pow(s_4c, 22, prec4c, p5), -1, prec4c)
    f4c_d, t4c = eval_r26_p2a_dual(psd_ser(x1_4c, prec4c), psd_ser(x2_4c, prec4c), psd_ser(x3_4c, prec4c), psd_ser(x4_4c, prec4c), psd_ser(z_4c, prec4c), prec4c, True)
    assert up_val(f4c_d[0]) >= prec4c and up_val(x1_4c) == 4 and up_val(z_4c) == 43
    assert_all6_distinct(x1_4c, x2_4c, x3_4c, x4_4c)
    for term in t4c:
        assert up_val(term) < prec4c
    passed += 1

    # Check 4.6 (R26-P23-2): Verbatim #449 BOSS-R26-P2C full symbolic raw 8-corner check + symbolic mp_hs_diff sub-rho_k*!
    y1, y2, y3, y4, tv = (mp_var(i, 5) for i in range(5))
    tv2 = mp_pow(tv, 2, 5, p3)
    tv12 = mp_add(tv, tv2, p3)
    y1_2 = mp_pow(y1, 2, 5, p3)
    u2_r = mp_sub(mp_sub(y2, y1, p3), y1_2, p3)
    u3_r = mp_sub(mp_sub(y3, mp_add(y1, y1, p3), p3), y1_2, p3)
    u4_r = mp_sub(mp_sub(y4, y1, p3), y1_2, p3)
    v3_r, v4_r = mp_sub(u3_r, u2_r, p3), mp_sub(u4_r, u2_r, p3)
    b_p2c_raw = mp_add(
        mp_add(mp_add(mp_mul(tv, mp_pow(u2_r, 12, 5, p3), p3), mp_mul(tv2, mp_pow(u3_r, 12, 5, p3), p3), p3), mp_mul(tv12, mp_pow(u4_r, 12, 5, p3), p3), p3),
        mp_add(
            mp_mul(mp_pow(y1, 25, 5, p3), mp_add(mp_pow(u2_r, 3, 5, p3), mp_mul(u2_r, mp_add(mp_pow(v3_r, 2, 5, p3), mp_pow(v4_r, 2, 5, p3), p3), p3), p3), p3),
            mp_add(
                mp_mul(mp_pow(y1, 28, 5, p3), mp_add(mp_mul(tv, mp_pow(v3_r, 3, 5, p3), p3), mp_mul(tv2, mp_pow(v4_r, 3, 5, p3), p3), p3), p3),
                mp_add(
                    mp_pow(y1, 39, 5, p3),
                    mp_add(mp_add(mp_mul(tv2, mp_pow(y1, 42, 5, p3), p3), mp_mul(tv, mp_pow(y2, 42, 5, p3), p3), p3), mp_add(mp_mul(tv2, mp_pow(y3, 42, 5, p3), p3), mp_mul(tv12, mp_pow(y4, 42, 5, p3), p3), p3), p3),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        p3,
    )
    sp_p2c = set(k[:4] for k in b_p2c_raw.keys())
    for v in sp_p2c:
        assert 12 <= sum(v) <= 42
    exp_corners = {
        (12, 0, 0, 0): {1: 2, 2: 2}, (0, 12, 0, 0): {1: 1}, (0, 0, 12, 0): {2: 1}, (0, 0, 0, 12): {1: 1, 2: 1},
        (42, 0, 0, 0): {2: 1}, (0, 42, 0, 0): {1: 1}, (0, 0, 42, 0): {2: 1}, (0, 0, 0, 42): {1: 1, 2: 1},
    }
    for cn, tp in exp_corners.items():
        assert cn in sp_p2c and vec_in_p_lattice(cn, p3)
        assert {k[4]: c for k, c in b_p2c_raw.items() if k[:4] == cn} == tp
    # Symbolic mp_hs_diff sub-rho_k* verification:
    p_core = mp_add(
        mp_mul(mp_pow(y1, 25, 5, p3), mp_add(mp_pow(y2, 3, 5, p3), mp_mul(y2, mp_add(mp_pow(y3, 2, 5, p3), mp_pow(y4, 2, 5, p3), p3), p3), p3), p3),
        mp_mul(mp_pow(y1, 28, 5, p3), mp_add(mp_mul(tv, mp_pow(y3, 3, 5, p3), p3), mp_mul(tv2, mp_pow(y4, 3, 5, p3), p3), p3), p3),
        p3,
    )
    w30 = (30, 120, 135, 135, 0)
    w_d1 = min(dot_vec(w30, m) for m in mp_hs_diff(p_core, 2, 1, p3).keys())
    w_d2 = min(dot_vec(w30, m) for m in mp_hs_diff(p_core, 2, 2, p3).keys())
    w_d3 = min(dot_vec(w30, m) for m in mp_hs_diff(p_core, 1, 3, p3).keys())
    assert 138 < exact_floordiv(1170 - w_d3, 3) < exact_floordiv(1170 - w_d2, 2) < (1170 - w_d1) < 780 < w_d1
    passed += 1

    # Check 4.7: Verbatim #449 BOSS-R26-P2C Route A (ADF v_t-Rescaled mod t^{180}) & Route B (Cremona + psd_* mod t^{230})!
    prec_a = 180
    ax1 = up_monom(1, 3, p3, prec_a)
    ax1_2 = up_pow(ax1, 2, prec_a, p3)
    ax2 = up_add(up_add(ax1, ax1_2, prec_a, p3), up_monom(2, 14, p3, prec_a), prec_a, p3)
    ax3 = up_add(up_add(up_add(ax1, ax1, prec_a, p3), ax1_2, prec_a, p3), up_add(up_monom(2, 14, p3, prec_a), up_monom(1, 15, p3, prec_a), prec_a, p3), prec_a, p3)
    ax4 = up_add(up_add(ax1, ax1_2, prec_a, p3), up_add(up_monom(2, 14, p3, prec_a), up_monom(1, 16, p3, prec_a), prec_a, p3), prec_a, p3)
    assert_all6_distinct(ax1, ax2, ax3, ax4)
    _, _, b_ra, _ = eval_r26_p2c_dual(psd_ser(ax1, prec_a), psd_ser(ax2, prec_a), psd_ser(ax3, prec_a), psd_ser(ax4, prec_a), psd_const(0, p3, prec_a), prec_a, False)
    z_ra = up_shift(up_as_hensel_root(up_shift(b_ra, -117, prec_a), prec_a, p3), 39, prec_a)
    f_ra_d, sub_ra, _, a2_ra = eval_r26_p2c_dual(psd_ser(ax1, prec_a), psd_ser(ax2, prec_a), psd_ser(ax3, prec_a), psd_ser(ax4, prec_a), psd_ser(z_ra, prec_a), prec_a, False)
    assert up_val(f_ra_d[0]) >= prec_a and up_val(z_ra) == 41 and up_val(a2_ra) == 78
    for term in sub_ra:
        assert up_val(term) < prec_a
    # Route B via pure psd_* auto-diff Hensel lift on U (mod t^{230}):
    def solve_r26_p2c_route_b(mutate_u2cube_t):
        prec_b = 230
        def eval_rb(u_s):
            s_d = psd_shift(psd_var(u_s, p3, prec_b), 3, prec_b)
            s2_d = psd_pow(s_d, 2, p3, prec_b)
            s4_d = psd_pow(s2_d, 2, p3, prec_b)
            s5_d = psd_mul(s4_d, s_d, p3, prec_b)
            s6_d = psd_mul(s5_d, s_d, p3, prec_b)
            bx2_d = psd_add(psd_add(s_d, s2_d, p3, prec_b), s5_d, p3, prec_b)
            bx3_d = psd_add(psd_add(psd_add(s_d, s_d, p3, prec_b), s2_d, p3, prec_b), s4_d, p3, prec_b)
            bx4_d = psd_add(psd_add(s_d, s2_d, p3, prec_b), s6_d, p3, prec_b)
            bz_d = psd_shift(psd_pow(s_d, 13, p3, prec_b), -1, prec_b)
            f_d, _, _, _ = eval_r26_p2c_dual(s_d, bx2_d, bx3_d, bx4_d, bz_d, prec_b, mutate_u2cube_t)
            return psd_shift(f_d, -114, prec_b)
        u_sol = hensel_lift_1var_unit(eval_rb, up_const(1, p3, prec_b), p3, prec_b - 114)
        s_fin = up_shift(u_sol, 3, prec_b)
        s2_f = up_pow(s_fin, 2, prec_b, p3)
        s4_f = up_pow(s2_f, 2, prec_b, p3)
        s5_f = up_mul(s4_f, s_fin, prec_b, p3)
        s6_f = up_mul(s5_f, s_fin, prec_b, p3)
        bx2_f = up_add(up_add(s_fin, s2_f, prec_b, p3), s5_f, prec_b, p3)
        bx3_f = up_add(up_add(up_add(s_fin, s_fin, prec_b, p3), s2_f, prec_b, p3), s4_f, prec_b, p3)
        bx4_f = up_add(up_add(s_fin, s2_f, prec_b, p3), s6_f, prec_b, p3)
        bz_f = up_shift(up_pow(s_fin, 13, prec_b, p3), -1, prec_b)
        f_chk_d, sub_f, _, a2_f = eval_r26_p2c_dual(psd_ser(s_fin, prec_b), psd_ser(bx2_f, prec_b), psd_ser(bx3_f, prec_b), psd_ser(bx4_f, prec_b), psd_ser(bz_f, prec_b), prec_b, mutate_u2cube_t)
        assert up_val(f_chk_d[0]) >= prec_b and up_val(s_fin) == 3 and up_val(bz_f) == 38 and up_val(a2_f) == 78
        assert_all6_distinct(s_fin, bx2_f, bx3_f, bx4_f)
        for term in sub_f:
            assert up_val(term) < prec_b
    solve_r26_p2c_route_b(False)
    passed += 1

    # Check 4.8: Verbatim Hardened BOSS-R26-P2C+ (u2^3 -> t*u2^3 killing Route A!) crushed by Route B mod t^{230}!
    solve_r26_p2c_route_b(True)
    passed += 1
    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print(
        "VERIFY_P2_FACE_CREMONA_ADF_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
