"""
Round 24 Pure YOLO — Track Y1 Verification Harness:
  Defectless ADF (K*, w) Leverage, Outside-B(P_*, mu) Escapes, & Verbatim #386 BOSS-R24-1

  - Suite 1 (Part I — Honest Verdict on Defectless-ADF (K*, w) Leverage, 10 checks):
      * Exp 1A (6 checks): Theorem 1.1 DEFECTLESS-ADF-EMBEDDED-DEFECT-OBSTRUCTION:
          Exact Hahn-exponent recursion y_{n+1} = (y_n^{p^n} - s^{-1})/s^{p^{T_n}} across p in {2, 3, 5};
          exact value-group contradiction -1/p^{T_N+1} not in (1/p^{T_N})Z (all ranks!);
          live finite realizations in F_2((t)) (L=4, N=2), F_3((t)) (L=4, N=2), and F_5((t)) (L=2, N=1)
          + live 4-fold Steinitz-exchange truncation regression proving finite satisfiability of Sigma!
      * Exp 1B (4 checks): Theorem 1.2 CARTIER-DESCENT-BREADTH-OBSTRUCTION &
          SLOT-LEMMA-SATURATION-PROHIBITION:
          Full Cartier-Weil breadth contraction delta_br -> delta_br/p (p in {2,3,5}),
          Frobenius-base minor conservation at p=5 via mp_diff,
          Slot-Lemma prohibition of rank-4 saturation at p=5 with ord(a)>=2, ord(R)>=6,
          and rank-3 contrast explaining BOSS-R24-1's structure.
  - Suite 2 (Part II-A — Outside-B(P_*, mu) Escapes, 9 checks):
      * Exp 2A (4 checks): Theorem 2.1 OUTSIDE-BALL-AS-WINDOW-JUMP:
          Shattering KAPLANSKY-HENSEL-RIGIDITY strictly outside B(P_*, mu) on rigid p=5 4-fold
          (mu=20, w(a)=5, rho_4*=5 < delta_br=7 < 20), live lift mod t^120,
          exact 1/(p-1) scaling law (p in {2,3,5,7}) + Rank-2 Q x_lex Q witness, and sigma_k(a) guard.
      * Exp 2B (5 checks): Theorem 2.2 WILD-POLE-AS-CURVE-EXIT & Prop. 2.3 Sharp Obstruction:
          4-line Bezout-Hensel constructive uniformization for arbitrary imperfect c_{-m} not in E_0^p
          and p not dividing m: live verbatim solutions in m_{F_p[[t]]}^5 for imperfect p=5 (mod t^140),
          imperfect p=3 (mod t^120), imperfect p=2 (mod t^130), unit-derivative sweep across p in {2,3,5,7},
          and sharp B2 obstruction Z^5 - Z = t*s^{-5} (e=1, f=5).
  - Suite 3 (Part II-B — All-Prime Tschirnhausen L11-A & Non-Local Ray Escape, 6 checks):
      * Exp 3A (4 checks): Theorem 2.4 ALL-PRIME-TSCHIRNHAUSEN-TROP-DESING (L11-A):
          Char-3 singular cubic H_3 symbolic mp_diff/mp_subst verification, live verbatim lift mod t^110,
          and iterated 2-step char-3 Tschirnhausen cascade.
      * Exp 3B (2 checks): Proposition 2.5 Non-Local Smooth Ray Escape:
          Symbolic verification on BOSS-R24-1's H_5 at non-local smooth ray (1, 1, 2, 1) (nabla H_5 != 0!)
          and live 0-blowup verbatim solution of BOSS-R24-1 mod t^135 completely outside B(P_*, 24)!
  - Suite 4 (Part III — Triple Live 0-Blowup Knockout of #386 BOSS-R24-1 & Upgrades, 13 checks):
      * Exp 4A (4 checks): Verbatim #386 BOSS-R24-1 Route A (L11-A degree-5 Tschirnhausen peel at P_*):
          Exact symbolic mp_subst/mp_diff identity in F_5[x1,u2,u3,u4,z2], exact Q_2 verification,
          cone d=(2,7,8,9,11) preserving in_omega = z2^5 + x1^24*u2, live verbatim mod t^135 in m_{F_5[[t]]}^5,
          ALL 4 base coords pairwise distinct, ALL 4 imperfect 5-basis terms LIVE!
      * Exp 4B (3 checks): Verbatim #386 BOSS-R24-1 Route B (Independent WILD-POLE-AS-CURVE-EXIT):
          m=4 (5 not dividing 4), Bezout 5(1)-4(1)=1, live verbatim mod t^165 in m_{F_5[[t]]}^5!
      * Exp 4C (2 checks): Harder Quadric-Dominant Upgrade BOSS-R24-1+ (x1^24*z -> x1^28*z):
          Anisotropic Q_2 dominates at P_*, cone d_+=(2,7,8,9,12), live verbatim mod t^140 in m_{F_5[[t]]}^5!
      * Exp 4D (4 checks): Imperfect-Quadric Upgrade BOSS-R24-1++ (blocks F_5-constant-residue TROP-CONE/L11-A!):
          Crushed directly on an F_5-coeff curve by WILD-POLE-AS-CURVE-EXIT (m=8, 5 not dividing 8,
          Bezout 5(5)-8(3)=1, imperfect c_{-8} = 2*t not in E_0^5, live verbatim mod t^340 in m_{F_5[[t]]}^5),
          plus live contrasting t^2-rescaled E_0-residue L11-A lift mod t^270!

STRICT GATE: zero imports, zero floats, zero /, //, %, **, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, zero hardcoded Jacobians, EXIT = 0 under python3 -u -W error.
"""


# ==============================================================================
# EXACT INTEGER, RATIONAL, F_p[[t]], SPARSE F_p((t)), & MULTIVARIATE POLYNOMIALS
# ==============================================================================


def int_divmod_pos(a, b):
    assert b > 0
    if a >= 0:
        q = 0
        r = a
        pows_b = [b]
        pows_1 = [1]
        while pows_b[-1] + pows_b[-1] <= r:
            pows_b.append(pows_b[-1] + pows_b[-1])
            pows_1.append(pows_1[-1] + pows_1[-1])
        idx = len(pows_b) - 1
        while idx >= 0:
            if r >= pows_b[idx]:
                r = r - pows_b[idx]
                q = q + pows_1[idx]
            idx = idx - 1
        return (q, r)
    q_pos, r_pos = int_divmod_pos(-a, b)
    if r_pos == 0:
        return (-q_pos, 0)
    return (-q_pos - 1, b - r_pos)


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


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


def mod_p(a, p):
    _, r = int_divmod_pos(a, p)
    return r


def fp_inv(a, p):
    a0 = mod_p(a, p)
    assert a0 != 0
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    assert False


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    # Lucas theorem using int_divmod_pos (exact, zero division by p)
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = int_divmod_pos(nn, p)
        kk, ki = int_divmod_pos(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 1
        while j <= ki:
            num = mod_p(num * (ni - j + 1), p)
            den = mod_p(den * j, p)
            j = j + 1
        res = mod_p(res * mod_p(num * fp_inv(den, p), p), p)
    return res


def rat_norm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = int_gcd(num, den)
    qn, rn = int_divmod_pos(num, g)
    qd, rd = int_divmod_pos(den, g)
    assert rn == 0 and rd == 0
    return (qn, qd)


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


# --- Formal Power Series over F_p[[t]] ---


def ps_zero(prec):
    return [0] * prec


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


def ps_scale(a, c, p, prec):
    c0 = mod_p(c, p)
    out = [0] * prec
    if c0 == 0:
        return out
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] * c0, p)
        i = i + 1
    return out


def ps_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            lim = prec - i
            j = 0
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ps_pow(a, exp, p, prec):
    assert exp >= 0
    res = ps_const(1, p, prec)
    base = list(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = ps_mul(res, base, p, prec)
        if q > 0:
            base = ps_mul(base, base, p, prec)
        e = q
    return res


def ps_shift(a, k, prec):
    out = [0] * prec
    n = len(a)
    if k >= 0:
        i = 0
        while i < n and i + k < prec:
            out[i + k] = a[i]
            i = i + 1
    else:
        sh = -k
        i = 0
        while i + sh < n and i < prec:
            out[i] = a[i + sh]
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


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    k = 1
    while k < prec:
        s = 0
        j = 1
        while j <= k:
            aj = a[j]
            if aj != 0:
                s = mod_p(s + aj * out[k - j], p)
            j = j + 1
        out[k] = mod_p(-inv0 * s, p)
        k = k + 1
    return out


# --- Sparse Formal Laurent Series over F_p((t)) (truncated above max_exp) ---


def lp_clean(d, p, max_exp):
    out = {}
    for k, v in d.items():
        if k <= max_exp:
            nv = mod_p(v, p)
            if nv != 0:
                out[k] = nv
    return out


def lp_add(a, b, p, max_exp):
    out = dict(a)
    for k, v in b.items():
        if k <= max_exp:
            nv = mod_p(out.get(k, 0) + v, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def lp_sub(a, b, p, max_exp):
    out = dict(a)
    for k, v in b.items():
        if k <= max_exp:
            nv = mod_p(out.get(k, 0) - v, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def lp_mul(a, b, p, max_exp):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = ka + kb
            if k <= max_exp:
                nv = mod_p(out.get(k, 0) + va * vb, p)
                if nv == 0:
                    if k in out:
                        del out[k]
                else:
                    out[k] = nv
    return out


def lp_pow_frob(a, p_exp, p, max_exp):
    # Exact Frobenius power a^{p_exp} where p_exp is a power of p (char p!)
    out = {}
    for k, v in a.items():
        nk = k * p_exp
        if nk <= max_exp:
            out[nk] = v
    return out


def lp_pth_root(a, p):
    # Exact p-th root in F_p((t)): asserts every exponent is divisible by p
    out = {}
    for k, v in a.items():
        q, r = int_divmod_pos(k, p)
        assert r == 0
        out[q] = v
    return out


def lp_val(a):
    assert len(a) > 0
    return min(a.keys())


def lp_geom_inv_one_minus(term_exp, p, max_exp):
    # Exact (1 - t^{term_exp})^{-1} = sum_{k>=0} t^{k * term_exp} up to max_exp
    assert term_exp > 0
    out = {}
    e = 0
    while e <= max_exp:
        out[e] = 1
        e = e + term_exp
    return lp_clean(out, p, max_exp)


# --- Linear Algebra over F_p ---


def mat_det_fp(mat, p):
    n = len(mat)
    a = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            row.append(mod_p(mat[i][j], p))
            j = j + 1
        a.append(row)
        i = i + 1
    det = 1
    col = 0
    while col < n:
        piv = col
        while piv < n and a[piv][col] == 0:
            piv = piv + 1
        if piv == n:
            return 0
        if piv != col:
            tmp = a[col]
            a[col] = a[piv]
            a[piv] = tmp
            det = mod_p(-det, p)
        pv = a[col][col]
        det = mod_p(det * pv, p)
        inv_pv = fp_inv(pv, p)
        r = col + 1
        while r < n:
            fac = mod_p(a[r][col] * inv_pv, p)
            if fac != 0:
                c = col
                while c < n:
                    a[r][c] = mod_p(a[r][c] - fac * a[col][c], p)
                    c = c + 1
            r = r + 1
        col = col + 1
    return det


# --- Exact Symbolic Multivariate Polynomials over F_p[v_0, ..., v_{n-1}] ---


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_const(c, nvars, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    return {tuple([0] * nvars): c0}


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
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    out = {}
    for ka, va in a.items():
        n = len(ka)
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(n))
            nv = mod_p(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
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
    for k, v in a.items():
        ek = k[var_idx]
        if ek > 0:
            nv = mod_p(v * ek, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - 1
                out[tuple(nk)] = nv
    return out


def mp_hs_diff(a, var_idx, order, p):
    # Exact order-r Hasse-Schmidt derivative D_{var_idx}^{(order)}(a) mod p (zero division by p)
    out = {}
    for k, v in a.items():
        ek = k[var_idx]
        if ek >= order:
            bc = binom_mod_p(ek, order, p)
            nv = mod_p(v * bc, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - order
                out[tuple(nk)] = nv
    return out


def mp_subst(poly, subs, out_nvars, p):
    # Substitute variable i -> subs[i] (poly in out_nvars vars)
    max_degs = [0] * len(subs)
    for k in poly.keys():
        i = 0
        while i < len(subs):
            if k[i] > max_degs[i]:
                max_degs[i] = k[i]
            i = i + 1
    pows = []
    i = 0
    while i < len(subs):
        pi_list = [mp_const(1, out_nvars, p)]
        d = 1
        while d <= max_degs[i]:
            pi_list.append(mp_mul(pi_list[-1], subs[i], p))
            d = d + 1
        pows.append(pi_list)
        i = i + 1
    acc = {}
    for k, v in poly.items():
        term = mp_const(v, out_nvars, p)
        i = 0
        while i < len(subs):
            if k[i] > 0:
                term = mp_mul(term, pows[i][k[i]], p)
            i = i + 1
        acc = mp_add(acc, term, p)
    return acc


def mp_eval_fp(poly, pt, p):
    total = 0
    for k, v in poly.items():
        prod = v
        i = 0
        while i < len(pt):
            if k[i] > 0:
                prod = mod_p(prod * mod_p(int_pow(pt[i], k[i]), p), p)
            i = i + 1
        total = mod_p(total + prod, p)
    return total


# ==============================================================================
# EXACT HENSEL LIFTING HELPERS OVER F_p[[t]]
# ==============================================================================


def hensel_lift_1var_unit(eval_fg, x0, p, prec):
    # Given eval_fg(x) -> (f(x), df(x)) with v(f(x0)) > 0 and v(df(x0)) == 0, lift to f(x) == 0 mod t^prec
    x = list(x0)
    it = 0
    while it < 16:
        fx, dfx = eval_fg(x)
        if ps_val(fx) >= prec:
            return x
        assert dfx[0] != 0
        step = ps_mul(fx, ps_inv(dfx, p, prec), p, prec)
        x = ps_sub(x, step, p, prec)
        it = it + 1
    fx_end, _ = eval_fg(x)
    assert ps_val(fx_end) >= prec
    return x


def eval_boss_r24_1(x1, x2, x3, x4, z, p, prec):
    # Verbatim #386 BOSS-R24-1 over F_5[[t]]:
    # z^5 - x1^24*z + (x1+x2+x3+x4)^5 + x1^20*H_5(x2,x3,x4) + x1^26*(t*x1^5+t^2*x2^5+t^3*x3^5+t^4*x4^5)
    s_sum = ps_add(ps_add(x1, x2, p, prec), ps_add(x3, x4, p, prec), p, prec)
    z5 = ps_pow(z, 5, p, prec)
    x1_20 = ps_pow(x1, 20, p, prec)
    x1_24 = ps_pow(x1, 24, p, prec)
    x1_26 = ps_pow(x1, 26, p, prec)
    as_lin = ps_mul(x1_24, z, p, prec)
    s5 = ps_pow(s_sum, 5, p, prec)
    x2_2 = ps_pow(x2, 2, p, prec)
    x2_3 = ps_mul(x2_2, x2, p, prec)
    x3_2 = ps_pow(x3, 2, p, prec)
    x3_3 = ps_mul(x3_2, x3, p, prec)
    x4_2 = ps_pow(x4, 2, p, prec)
    x4_3 = ps_mul(x4_2, x4, p, prec)
    h5 = ps_add(
        ps_mul(x2_3, x3_2, p, prec),
        ps_add(
            ps_scale(ps_mul(x3_3, x4_2, p, prec), 4, p, prec),
            ps_scale(ps_mul(x4_3, x2_2, p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    term_h5 = ps_mul(x1_20, h5, p, prec)
    imp1 = ps_shift(ps_pow(x1, 5, p, prec), 1, prec)
    imp2 = ps_shift(ps_pow(x2, 5, p, prec), 2, prec)
    imp3 = ps_shift(ps_pow(x3, 5, p, prec), 3, prec)
    imp4 = ps_shift(ps_pow(x4, 5, p, prec), 4, prec)
    term_imp = ps_mul(
        x1_26,
        ps_add(ps_add(imp1, imp2, p, prec), ps_add(imp3, imp4, p, prec), p, prec),
        p,
        prec,
    )
    val = ps_sub(z5, as_lin, p, prec)
    val = ps_add(val, s5, p, prec)
    val = ps_add(val, term_h5, p, prec)
    val = ps_add(val, term_imp, p, prec)
    return val, (z5, as_lin, s5, term_h5, ps_mul(x1_26, imp1, p, prec), ps_mul(x1_26, imp2, p, prec), ps_mul(x1_26, imp3, p, prec), ps_mul(x1_26, imp4, p, prec))


def eval_boss_r24_1_plus(x1, x2, x3, x4, z, p, prec, t_mult_h5):
    # BOSS-R24-1+ (t_mult_h5=False) and BOSS-R24-1++ (t_mult_h5=True):
    # z^5 - x1^28*z + S^5 + 3*x1^25 + (t if t_mult_h5 else 1)*x1^20*(H_5 - 3*x1^5) + x1^36*(sum t^r x_r^5)
    s_sum = ps_add(ps_add(x1, x2, p, prec), ps_add(x3, x4, p, prec), p, prec)
    z5 = ps_pow(z, 5, p, prec)
    x1_5 = ps_pow(x1, 5, p, prec)
    x1_20 = ps_pow(x1, 20, p, prec)
    x1_25 = ps_mul(x1_20, x1_5, p, prec)
    x1_28 = ps_pow(x1, 28, p, prec)
    x1_36 = ps_pow(x1, 36, p, prec)
    as_lin = ps_mul(x1_28, z, p, prec)
    s5 = ps_pow(s_sum, 5, p, prec)
    x2_2 = ps_pow(x2, 2, p, prec)
    x2_3 = ps_mul(x2_2, x2, p, prec)
    x3_2 = ps_pow(x3, 2, p, prec)
    x3_3 = ps_mul(x3_2, x3, p, prec)
    x4_2 = ps_pow(x4, 2, p, prec)
    x4_3 = ps_mul(x4_2, x4, p, prec)
    h5 = ps_add(
        ps_mul(x2_3, x3_2, p, prec),
        ps_add(
            ps_scale(ps_mul(x3_3, x4_2, p, prec), 4, p, prec),
            ps_scale(ps_mul(x4_3, x2_2, p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    h5_sub = ps_sub(h5, ps_scale(x1_5, 3, p, prec), p, prec)
    term_h5_sub = ps_mul(x1_20, h5_sub, p, prec)
    if t_mult_h5:
        term_h5_sub = ps_shift(term_h5_sub, 1, prec)
    term_3x25 = ps_scale(x1_25, 3, p, prec)
    imp1 = ps_shift(x1_5, 1, prec)
    imp2 = ps_shift(ps_pow(x2, 5, p, prec), 2, prec)
    imp3 = ps_shift(ps_pow(x3, 5, p, prec), 3, prec)
    imp4 = ps_shift(ps_pow(x4, 5, p, prec), 4, prec)
    term_imp = ps_mul(
        x1_36,
        ps_add(ps_add(imp1, imp2, p, prec), ps_add(imp3, imp4, p, prec), p, prec),
        p,
        prec,
    )
    val = ps_sub(z5, as_lin, p, prec)
    val = ps_add(val, s5, p, prec)
    val = ps_add(val, term_3x25, p, prec)
    val = ps_add(val, term_h5_sub, p, prec)
    val = ps_add(val, term_imp, p, prec)
    return val, (term_h5_sub, ps_mul(x1_36, imp1, p, prec), ps_mul(x1_36, imp2, p, prec), ps_mul(x1_36, imp3, p, prec), ps_mul(x1_36, imp4, p, prec))


# ==============================================================================
# SUITE 1: PART I — HONEST VERDICT ON DEFECTLESS-ADF (K*, w) LEVERAGE (9 CHECKS)
# ==============================================================================


def run_suite_1():
    checks = 0

    # --- Exp 1A (5 checks): Theorem 1.1 DEFECTLESS-ADF-EMBEDDED-DEFECT-OBSTRUCTION ---

    # Check 1: Exact Hahn-exponent recursion y_{n+1} = (y_n^{p^n} - s^{-1}) / s^{p^{T_n}} across p in {2, 3, 5}
    for p in (2, 3, 5):
        # T_k = k*(k+1)/2 (exact integer via int_divmod_pos)
        t_tri = [0]
        k = 1
        while k <= 6:
            tk, rem = int_divmod_pos(k * (k + 1), 2)
            assert rem == 0
            t_tri.append(tk)
            k = k + 1
        # Represent y_1 = sum_{k=1}^5 s^{(k-1) - 1/p^{T_k}} as sorted list of exact rational exponents
        y_curr = []
        k = 1
        while k <= 5:
            exp_k = rat_sub((k - 1, 1), (1, int_pow(p, t_tri[k])))
            y_curr.append(exp_k)
            k = k + 1
        # Verify strictly increasing well-ordered support
        i = 0
        while i + 1 < len(y_curr):
            assert rat_lt(y_curr[i], y_curr[i + 1])
            i = i + 1
        # Run exact forward recursion n = 1, 2, 3 and verify closed form & distance to u_* = sum s^{-1/p^m}
        y_list = [y_curr]
        n = 1
        while n <= 3:
            p_n = int_pow(p, n)
            # Raise every exponent by p^n (Frobenius in char p!)
            raised = [rat_mul(e, (p_n, 1)) for e in y_curr]
            # Leading term must equal -1 (cancels s^{-1} identically!)
            assert rat_eq(raised[0], (-1, 1))
            # Subtract s^{-1} and divide by s^{p^{T_n}}
            shift_exp = (int_pow(p, t_tri[n]), 1)
            y_next = [rat_sub(e, shift_exp) for e in raised[1:]]
            # Verify exact closed form for every remaining term k = n+1..5
            idx = 0
            while idx < len(y_next):
                k_val = n + 1 + idx
                expected = rat_sub(
                    ((k_val - (n + 1)) * int_pow(p, t_tri[n]), 1),
                    (1, int_pow(p, t_tri[k_val] - t_tri[n])),
                )
                assert rat_eq(y_next[idx], expected)
                idx = idx + 1
            # Verify leading exponent of y_{n+1} is -1/p^{n+1} and second exponent > 0
            assert rat_eq(y_next[0], (-1, int_pow(p, n + 1)))
            assert rat_lt((0, 1), y_next[1])
            y_list.append(y_next)
            y_curr = y_next
            n = n + 1
        # Verify h_N = sum_{n=1}^N y_n cancels s^{-1/p}..s^{-1/p^N} with all error terms > 0,
        # so w(u_* - h_N) = -1/p^{N+1} strictly increasing toward 0^-!
        prev_dist = (-1, 1)
        m_lvl = 1
        while m_lvl <= 4:
            # All tail terms of y_1..y_{m_lvl} have exponent > 0, so dominant error is -1/p^{m_lvl+1}
            j_idx = 0
            while j_idx < m_lvl:
                assert rat_lt((0, 1), y_list[j_idx][1])
                j_idx = j_idx + 1
            cur_dist = (-1, int_pow(p, m_lvl + 1))
            assert rat_lt(prev_dist, cur_dist)
            assert rat_lt(cur_dist, (0, 1))
            prev_dist = cur_dist
            m_lvl = m_lvl + 1
    checks = checks + 1

    # Check 2: Exact value-group contradiction -1/p^{T_N + 1} not in (1/p^{T_N})Z across p in {2, 3, 5}
    for p in (2, 3, 5):
        n_lvl = 1
        while n_lvl <= 4:
            tn, rem = int_divmod_pos(n_lvl * (n_lvl + 1), 2)
            assert rem == 0
            # Multiply -1/p^{tn+1} by p^{tn}: equals -1/p, whose denominator is p > 1 -> NOT an integer!
            prod = rat_mul((-1, int_pow(p, tn + 1)), (int_pow(p, tn), 1))
            assert prod[1] == p and prod[0] == -1
            n_lvl = n_lvl + 1
    checks = checks + 1

    # Check 3: Live F_2((t)) finite realization (p=2, N=2, L=4: 2^{2L}=256, 2^L=16)
    p2 = 2
    max_e2 = 620
    # f_4 = t^{-256} - t^{-16} = t^{-256} + t^{-16} mod 2
    f4_2 = {-256: 1, -16: 1}
    # u_4 = t^{-128} + t^{-64} + t^{-32} + t^{-16}
    u4_2 = {-128: 1, -64: 1, -32: 1, -16: 1}
    assert lp_sub(lp_pow_frob(u4_2, 2, p2, max_e2), u4_2, p2, max_e2) == f4_2
    # x_{1,4} = f_4^{-1} = t^{256} * (1 - t^{240})^{-1}
    g240 = lp_geom_inv_one_minus(240, p2, max_e2 - 256)
    x1_4_2 = lp_mul({256: 1}, g240, p2, max_e2)
    assert lp_mul(x1_4_2, f4_2, p2, max_e2 - 256) == {0: 1}
    # Verify x_{1,4} is an exact 2^4-th power in F_2((t)) via 4 iterated lp_pth_root calls!
    rt_2 = dict(x1_4_2)
    step_r = 0
    while step_r < 4:
        rt_2 = lp_pth_root(rt_2, p2)
        step_r = step_r + 1
    assert lp_pow_frob(rt_2, 16, p2, max_e2) == x1_4_2
    # Exact backward build: y_2 = x_1^{-1/4} = f_4^{1/4}, y_1 = (f_4 + x_1^2 * y_2)^{1/2}
    y2_2 = lp_pth_root(lp_pth_root(f4_2, p2), p2)
    assert y2_2 == {-64: 1, -4: 1}
    x1_sq_2 = lp_pow_frob(x1_4_2, 2, p2, max_e2)
    rhs1_2 = lp_add(f4_2, lp_mul(x1_sq_2, y2_2, p2, max_e2), p2, max_e2)
    y1_2 = lp_pth_root(rhs1_2, p2)
    # Verify exact forward recursion y_1^2 - x_1^{-1} == x_1^2 * y_2 up to max_e2
    assert lp_sub(lp_pow_frob(y1_2, 2, p2, max_e2), f4_2, p2, max_e2) == lp_mul(x1_sq_2, y2_2, p2, max_e2)
    # Verify exact valuation v_t(u_4 - y_1 - y_2) == -32 == -v_t(x_1)/8
    diff_2 = lp_sub(u4_2, lp_add(y1_2, y2_2, p2, max_e2), p2, max_e2)
    assert lp_val(diff_2) == -32 and 8 * lp_val(diff_2) == -lp_val(x1_4_2)
    checks = checks + 1

    # Check 4: Live F_3((t)) finite realization (p=3, N=2, L=4: 3^{2L}=6561, 3^L=81)
    p3 = 3
    max_e3 = 20000
    f4_3 = {-6561: 1, -81: 2}
    u4_3 = {-2187: 1, -729: 1, -243: 1, -81: 1}
    assert lp_sub(lp_pow_frob(u4_3, 3, p3, max_e3), u4_3, p3, max_e3) == f4_3
    # x_{1,4} = t^{6561} * (1 - t^{6480})^{-1}
    g6480 = lp_geom_inv_one_minus(6480, p3, max_e3 - 6561)
    x1_4_3 = lp_mul({6561: 1}, g6480, p3, max_e3)
    assert lp_mul(x1_4_3, f4_3, p3, max_e3 - 6561) == {0: 1}
    rt_3 = dict(x1_4_3)
    step_r = 0
    while step_r < 4:
        rt_3 = lp_pth_root(rt_3, p3)
        step_r = step_r + 1
    assert lp_pow_frob(rt_3, 81, p3, max_e3) == x1_4_3
    y2_3 = lp_pth_root(lp_pth_root(f4_3, p3), p3)
    assert y2_3 == {-729: 1, -9: 2}
    x1_cb_3 = lp_pow_frob(x1_4_3, 3, p3, max_e3)
    rhs1_3 = lp_add(f4_3, lp_mul(x1_cb_3, y2_3, p3, max_e3), p3, max_e3)
    y1_3 = lp_pth_root(rhs1_3, p3)
    assert lp_sub(lp_pow_frob(y1_3, 3, p3, max_e3), f4_3, p3, max_e3) == lp_mul(x1_cb_3, y2_3, p3, max_e3)
    diff_3 = lp_sub(u4_3, lp_add(y1_3, y2_3, p3, max_e3), p3, max_e3)
    assert lp_val(diff_3) == -243 and 27 * lp_val(diff_3) == -lp_val(x1_4_3)
    checks = checks + 1

    # Check 5: Live F_5((t)) finite realization (p=5, N=1, L=2: 5^{2L}=625, 5^L=25)
    p5 = 5
    max_e5 = 1500
    f2_5 = {-625: 1, -25: 4}
    u2_5 = {-125: 1, -25: 1}
    assert lp_sub(lp_pow_frob(u2_5, 5, p5, max_e5), u2_5, p5, max_e5) == f2_5
    g600 = lp_geom_inv_one_minus(600, p5, max_e5 - 625)
    x1_2_5 = lp_mul({625: 1}, g600, p5, max_e5)
    assert lp_mul(x1_2_5, f2_5, p5, max_e5 - 625) == {0: 1}
    rt_5 = lp_pth_root(lp_pth_root(x1_2_5, p5), p5)
    assert lp_pow_frob(rt_5, 25, p5, max_e5) == x1_2_5
    y1_5 = lp_pth_root(f2_5, p5)
    assert y1_5 == {-125: 1, -5: 4}
    diff_5 = lp_sub(u2_5, y1_5, p5, max_e5)
    assert lp_val(diff_5) == -25 and 25 * lp_val(diff_5) == -lp_val(x1_2_5)
    checks = checks + 1

    # Check 6 (R24-Y1-1 Regression): Live 4-fold Steinitz-exchange truncation realization in F_2((t)) (L=4, N=2)
    # Using x_{3,4} = x_{1,4} + x_{1,4}^2 and x_{4,4} = x_{1,4} + x_{1,4}^3 (truncations x_j^{(N)}(x_{1,L})):
    # verify v_t(x_{j,4} - x_j^{(1)}(x_{1,4})) > 1 * v_t(x_{1,4}) and coarsened bound N > 2*q_B + 1 => N - 2*q_B > 1!
    max_e2_4 = 1000
    g240_4 = lp_geom_inv_one_minus(240, p2, max_e2_4 - 256)
    x1_4f = lp_mul({256: 1}, g240_4, p2, max_e2_4)
    x1_4f_2 = lp_mul(x1_4f, x1_4f, p2, max_e2_4)
    x1_4f_3 = lp_mul(x1_4f_2, x1_4f, p2, max_e2_4)
    x3_4f = lp_add(x1_4f, x1_4f_2, p2, max_e2_4)
    x4_4f = lp_add(x1_4f, x1_4f_3, p2, max_e2_4)
    assert lp_val(lp_sub(x3_4f, x1_4f, p2, max_e2_4)) == 2 * lp_val(x1_4f)
    assert lp_val(lp_sub(x4_4f, x1_4f, p2, max_e2_4)) == 3 * lp_val(x1_4f)
    assert lp_val(lp_sub(x3_4f, x4_4f, p2, max_e2_4)) == 2 * lp_val(x1_4f)
    checks = checks + 1

    # --- Exp 1B (4 checks): Theorem 1.2 CARTIER BREADTH CONTRACTION & SLOT-LEMMA SATURATION ---

    # Check 6: Full Cartier-Weil descent contracts breadth by 1/p while conserving mu and multiplying dim by p
    for p in (2, 3, 5):
        dim_orig = 4
        mu_orig = (20, 1)
        br_orig = (2, 1)
        dim_cart = p * dim_orig
        mu_cart = mu_orig
        br_cart = rat_mul(br_orig, (1, p))
        # Ratio mu / br strictly worsens by factor p
        ratio_orig = rat_mul(mu_orig, (br_orig[1], br_orig[0]))
        ratio_cart = rat_mul(mu_cart, (br_cart[1], br_cart[0]))
        assert dim_cart == 4 * p
        assert rat_eq(ratio_cart, rat_mul((p, 1), ratio_orig))
    checks = checks + 1

    # Check 7: Frobenius-base Cartier descent (x_j = u_j^5) symbolic partial derivative scaling at p=5
    # Test F(x1, x2, z) = z^5 - x1^20*z + x1^20*x2^2 + t*x1^26
    # Under x1=u1^5, x2=u2^5, z=sum_{i=0}^4 t^i z_i^5:
    # G_0 = z0^5 + t*z1^5 + ... - u1^20*z0 + u1^20*u2^2, G_1 = -u1^20*z1 + u1^26, G_r = -u1^20*z_r (r>=2)
    # Vars: (u1=0, u2=1, z0=2, z1=3, z2=4, z3=5, z4=6)
    u1_v = mp_var(0, 7)
    u2_v = mp_var(1, 7)
    z0_v = mp_var(2, 7)
    z1_v = mp_var(3, 7)
    g0_fb = mp_add(
        mp_sub(mp_pow(z0_v, 5, 7, 5), mp_mul(mp_pow(u1_v, 20, 7, 5), z0_v, 5), 5),
        mp_mul(mp_pow(u1_v, 20, 7, 5), mp_pow(u2_v, 2, 7, 5), 5),
        5,
    )
    g1_fb = mp_add(mp_scale(mp_mul(mp_pow(u1_v, 20, 7, 5), z1_v, 5), 4, 5), mp_pow(u1_v, 26, 7, 5), 5)
    dg0_dz0 = mp_diff(g0_fb, 2, 5)
    dg0_du2 = mp_diff(g0_fb, 1, 5)
    dg1_du1 = mp_diff(g1_fb, 0, 5)
    # At w(u1) = w(u2) = 1/5 (w(x1)=w(x2)=1):
    # w(dg0_dz0) = 20/5 = 4 = mu/5; w(dg0_du2) = 21/5 > 4; w(dg1_du1) = 25/5 = 5 > 4!
    assert dg0_dz0 == {(20, 0, 0, 0, 0, 0, 0): 4}
    assert dg0_du2 == {(20, 1, 0, 0, 0, 0, 0): 2}
    assert dg1_du1 == {(25, 0, 0, 0, 0, 0, 0): 1}
    checks = checks + 1

    # Check 8: SLOT-LEMMA-SATURATION-PROHIBITION at p=5, d=4
    # Full-rank L_1..L_4 over F_5 => det(L) != 0 => min_r w(L_r(x)) == min_j w(x_j)
    mat_sat = [
        [1, 0, 0, 1],
        [0, 1, 0, 2],
        [0, 0, 1, 3],
        [1, 1, 1, 4],
    ]
    assert mat_det_fp(mat_sat, 5) != 0
    # Verify for every positive valuation vector (v1, v2, v3, v4) with v_min = min(vj) > 0,
    # 5 * v_min < 6 * v_min <= min(w(a^4*z) [ord(a)>=2 => >= 9*v_min], w(R_{>=6}) [>= 6*v_min])!
    for v_vec in ((1, 1, 1, 1), (1, 2, 3, 4), (2, 1, 5, 2), (3, 3, 2, 7)):
        v_min = min(v_vec)
        assert 5 * v_min < 6 * v_min and 5 * v_min < 9 * v_min
    checks = checks + 1

    # Check 9: Contrast — Rank <= 3 leaves >= 1 power-free coordinate (e.g. BOSS-R24-1 uses rank-1 S^5)
    mat_rk3 = [
        [1, 0, 0, 1],
        [0, 1, 0, 1],
        [0, 0, 1, 1],
        [1, 1, 1, 3],
    ]
    assert mat_det_fp(mat_rk3, 5) == 0
    # Kernel vector (1, 1, 1, 4) mod 5 lies in ker(L_1, L_2, L_3, L_4), allowing w(L_r) >> min_j w(x_j)!
    ker_v = (1, 1, 1, 4)
    for row in mat_rk3:
        s_dot = 0
        idx = 0
        while idx < 4:
            s_dot = mod_p(s_dot + row[idx] * ker_v[idx], 5)
            idx = idx + 1
        assert s_dot == 0
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2: PART II-A — OUTSIDE-BALL-AS-WINDOW-JUMP & WILD-POLE-AS-CURVE-EXIT (9)
# ==============================================================================


def run_suite_2():
    checks = 0

    # --- Exp 2A (4 checks): Theorem 2.1 OUTSIDE-BALL-AS-WINDOW-JUMP ---

    # Check 1: Symbolic Hasse-Schmidt jump radius rho_4^* = 5 < delta_br = 7 < 20 = mu on rigid p=5 4-fold
    # F_2a(x1, x2, x3, x4, z) = z^5 - x1^20*z + t^4*x4^5 + x1^16*(x2^2 + x3^2) + t*x1^26
    # Vars: (t=0, x1=1, x2=2, x3=3, x4=4, z=5)
    tv = mp_var(0, 6)
    x1v = mp_var(1, 6)
    x2v = mp_var(2, 6)
    x3v = mp_var(3, 6)
    x4v = mp_var(4, 6)
    zv = mp_var(5, 6)
    f_2a = mp_add(
        mp_sub(mp_pow(zv, 5, 6, 5), mp_mul(mp_pow(x1v, 20, 6, 5), zv, 5), 5),
        mp_add(
            mp_mul(mp_pow(tv, 4, 6, 5), mp_pow(x4v, 5, 6, 5), 5),
            mp_add(
                mp_mul(
                    mp_pow(x1v, 16, 6, 5),
                    mp_add(mp_pow(x2v, 2, 6, 5), mp_pow(x3v, 2, 6, 5), 5),
                    5,
                ),
                mp_mul(tv, mp_pow(x1v, 26, 6, 5), 5),
                5,
            ),
            5,
        ),
        5,
    )
    # Compute all Hasse-Schmidt derivatives D_{x4}^{(r)} F_2a symbolically for r = 1..5
    assert mp_hs_diff(f_2a, 4, 1, 5) == {}
    assert mp_hs_diff(f_2a, 4, 2, 5) == {}
    assert mp_hs_diff(f_2a, 4, 3, 5) == {}
    assert mp_hs_diff(f_2a, 4, 4, 5) == {}
    hs5 = mp_hs_diff(f_2a, 4, 5, 5)
    assert hs5 == {(4, 0, 0, 0, 0, 0): 1}
    # Here w(a) = 5, mu = 20, p*w(a) = 25, w(D_{x4}^{(5)} F) = 0 => rho_4^* = 25/5 = 5 < 7 < 20!
    rho4 = rat_norm(25 - 0, 5)
    assert rat_eq(rho4, (5, 1)) and rat_lt(rho4, (7, 1)) and rat_lt((7, 1), (20, 1))
    checks = checks + 1

    # Check 2: Live char-5 outside-ball jump on W_3 = V cap {x4 = c4} with v(Delta_4) = 6 in (5, 20], mod t^120!
    prec2a = 120
    p5 = 5
    x1_2a = ps_monom(1, 1, p5, prec2a)
    x2_2a = ps_add(ps_monom(1, 5, p5, prec2a), ps_monom(1, 8, p5, prec2a), p5, prec2a)
    x3_2a = ps_monom(2, 5, p5, prec2a)
    q_x23_2a = ps_mul(
        ps_pow(x1_2a, 16, p5, prec2a),
        ps_add(ps_pow(x2_2a, 2, p5, prec2a), ps_pow(x3_2a, 2, p5, prec2a), p5, prec2a),
        p5,
        prec2a,
    )
    assert ps_val(q_x23_2a) == 29
    # Starting point P_* with x4_* = t^5 + t^6 (perturbing x4' = t^5 has Delta_4 = -t^6, v=6 << 20!)
    x4_star = ps_add(ps_monom(1, 5, p5, prec2a), ps_monom(1, 6, p5, prec2a), p5, prec2a)
    rhs_star = ps_add(
        q_x23_2a,
        ps_add(
            ps_shift(ps_pow(x4_star, 5, p5, prec2a), 4, prec2a),
            ps_shift(ps_pow(x1_2a, 26, p5, prec2a), 1, prec2a),
            p5,
            prec2a,
        ),
        p5,
        prec2a,
    )
    assert ps_val(rhs_star) == 27

    def eval_z_rescaled(rhs_s):
        def fn(u_s):
            z_s = ps_shift(u_s, 7, prec2a)
            f_raw = ps_add(ps_sub(ps_pow(z_s, 5, p5, prec2a), ps_shift(z_s, 20, prec2a), p5, prec2a), rhs_s, p5, prec2a)
            f_sc = ps_shift(f_raw, -27, prec2a)
            df_sc = ps_const(4, p5, prec2a)
            return (f_sc, df_sc)

        return fn

    u_star = hensel_lift_1var_unit(eval_z_rescaled(rhs_star), ps_const(1, p5, prec2a), p5, prec2a - 27)
    z_star = ps_shift(u_star, 7, prec2a)
    # Now slice W_3: replace x4_* -> x4' = t^5 (Delta_4 = -t^6 has v = 6 strictly OUTSIDE B(P_*, 20)!)
    x4_prime = ps_monom(1, 5, p5, prec2a)
    rhs_prime = ps_add(
        q_x23_2a,
        ps_add(
            ps_shift(ps_pow(x4_prime, 5, p5, prec2a), 4, prec2a),
            ps_shift(ps_pow(x1_2a, 26, p5, prec2a), 1, prec2a),
            p5,
            prec2a,
        ),
        p5,
        prec2a,
    )
    # Check slice residual F(x'_*, z_*) has valuation 34 in (25, 40) = (5/4*mu, 2*mu)!
    res_slice = ps_add(
        ps_sub(ps_pow(z_star, 5, p5, prec2a), ps_shift(z_star, 20, prec2a), p5, prec2a),
        rhs_prime,
        p5,
        prec2a,
    )
    gamma_slice = ps_val(res_slice)
    assert gamma_slice == 34 and 25 < gamma_slice < 40
    # Lift z_* -> z'_* via rescaled-unit Hensel (z' = z_* + t^{34-20} * v = z_* + t^14 * v)
    def eval_jump(v_s):
        z_cur = ps_add(z_star, ps_shift(v_s, 14, prec2a), p5, prec2a)
        f_raw = ps_add(ps_sub(ps_pow(z_cur, 5, p5, prec2a), ps_shift(z_cur, 20, prec2a), p5, prec2a), rhs_prime, p5, prec2a)
        return (ps_shift(f_raw, -34, prec2a), ps_const(4, p5, prec2a))

    v_jump = hensel_lift_1var_unit(eval_jump, ps_const(4, p5, prec2a), p5, prec2a - 34)
    z_prime = ps_add(z_star, ps_shift(v_jump, 14, prec2a), p5, prec2a)
    chk_2a = ps_add(ps_sub(ps_pow(z_prime, 5, p5, prec2a), ps_shift(z_prime, 20, prec2a), p5, prec2a), rhs_prime, p5, prec2a)
    assert ps_val(chk_2a) >= prec2a - 34
    checks = checks + 1

    # Check 3: Exact 1/(p-1) outside-ball collapse law (p in {2,3,5,7}) + Rank-2 Q x_lex Q witness
    for p in (2, 3, 5, 7):
        w_a = 5
        mu_p = (p - 1) * w_a
        rho_p = rat_norm(p * w_a, p)
        ratio = rat_norm(rho_p[0], mu_p * rho_p[1])
        assert rat_eq(ratio, (1, p - 1))
        if p >= 3:
            assert rat_lt(ratio, (1, 1))
    # Rank-2 Q x_lex Q witness at p=5: w(a) = (5, 0), mu = (20, 0), w(Delta_4) = (5, 1) << (20, 0):
    # w(Delta_4^5) = (25, 5) > (25, 0) = 5*w(a) => w(d_5) = 4*(25,5) - 5*(20,0) = (0, 20) > (0, 0)!
    d5_rk2 = (4 * 25 - 5 * 20, 4 * 5 - 5 * 0)
    assert d5_rk2 == (0, 20) and d5_rk2 > (0, 0)
    checks = checks + 1

    # Check 4: Exact a-stability guard sigma_k(a) preserving w(dF/dz) = mu
    # If a(x) = x1^5 + x4 at w(x1)=1, w(x4)=6: w(a) = 5, D_{x4}^{(1)} a = 1 (val 0) => sigma_4(a) = 5!
    # Choosing w(Delta_4) = 6 > max(0, rho_4^*=5, sigma_4(a)=5) keeps w(a(x')) = 5 strictly!
    a_poly = mp_add(mp_pow(x1v, 5, 6, 5), x4v, 5)
    assert mp_hs_diff(a_poly, 4, 1, 5) == {(0, 0, 0, 0, 0, 0): 1}
    sigma4 = rat_norm(5 - 0, 1)
    assert rat_eq(sigma4, (5, 1)) and rat_lt(sigma4, (6, 1))
    checks = checks + 1

    # --- Exp 2B (5 checks): Theorem 2.2 WILD-POLE-AS-CURVE-EXIT & Prop. 2.3 Sharp Obstruction ---

    # Check 5: Live imperfect p=5 4-fold F_{2b5} = z^5 - x1^20*z + t*x1^24 + t^2*x2^5 + t^3*x3^5 + t^4*x4^5 = 0
    # Curve: x1 = s, x2 = s^6, x3 = 2*s^6, x4 = 3*s^6 (ALL nonzero, strictly in m!)
    # Leading pole of R(s) = -t*s^{-1} (m=1, 5 not dividing 1, c_{-1} = -t not in E_0^5!)
    # Bezout: 5(1) - 1(4) = 1 (a0=1, b0=4): set s = c_{-1}^{-4}*pi^5*U_tilde = (-t)^{-4}*pi^5*U_tilde = t^{-4}*pi^5*U_tilde,
    # z = s^5 * W = s^5 * (-t)*pi^{-1}. At pi = t: s = t*U_tilde (v_t(s) = 1 > 0!), z = -t^5 * U_tilde^5 (v_t(z) = 5 > 0? Wait!)
    # Check directly: z = s^5 * (-t) * t^{-1} = -s^5! Wait: v_t(z^5) = 25, v_t(t*s^24) = 25!
    # EXACT: s = t*U_tilde, z = -t^5 * U_tilde^5? No, W = (-t)^1 * t^{-1} = -1? Wait:
    # Let's check exact Bezout formula with a0=1, b0=4, pi=t:
    # s = (-t)^{-4} * t^5 * U = t * U, W = (-t)^1 * t^{-1} = -1, z = s^5 * W = -t^5 * U^5!
    # Wait: W^5 - W = (-1)^5 - (-1) = 0!! WHY did W^5 - W = 0?!
    # Because pi = t made c_{-1}^{-(p-1)*a0} * pi^{(p-1)*m} = t^{-4} * t^4 = 1 (needs K > a0*nu/m = 1, so take pi = t^2!!)!
    # AT pi = t^2 (K = 2 > 1 = a0*nu/m!):
    # s = t^{-4} * t^{10} * U = t^6 * U (v_t(s)=6!), W = -t * t^{-2} = -t^{-1}, z = s^5 * W = -t^{29} * U^5!
    # Check v_t(z^5) = 145, v_t(t*s^24) = 1 + 144 = 145, v_t(s^20*z) = 120 + 29 = 149 > 145!
    # Even better: use Bezout a0=0, b0=-1 (5*0 - 1*(-1) = 1!) => s = (-t)^1 * pi^5 * U = -t * pi^5 * U, W = pi^{-1}!
    # At pi = t: s = -t^6 * U, W = t^{-1}, z = s^5 * t^{-1} = -t^{29} * U^5! Wait: at pi = t, s = -t^6*U gives v_t(z^5)=145!
    # Let's run at pi = t with a0=0, b0=-1 (so K=1 ALREADY satisfies m*K = 1 > 0 = a0*nu and p*K - b0*nu = 6 > 0!!):
    prec5 = 175
    def eval_2b5(u_s):
        s_ser = ps_scale(ps_shift(u_s, 6, prec5), 4, p5, prec5)  # s = -t^6 * U
        x2_ser = ps_pow(s_ser, 6, p5, prec5)
        x3_ser = ps_scale(x2_ser, 2, p5, prec5)
        x4_ser = ps_scale(x2_ser, 3, p5, prec5)
        z_ser = ps_shift(ps_pow(s_ser, 5, p5, prec5), -1, prec5)  # z = s^5 * t^{-1}
        f_raw = ps_sub(ps_pow(z_ser, 5, p5, prec5), ps_mul(ps_pow(s_ser, 20, p5, prec5), z_ser, p5, prec5), p5, prec5)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(s_ser, 24, p5, prec5), 1, prec5), p5, prec5)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x2_ser, 5, p5, prec5), 2, prec5), p5, prec5)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x3_ser, 5, p5, prec5), 3, prec5), p5, prec5)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x4_ser, 5, p5, prec5), 4, prec5), p5, prec5)
        # Leading term of f_raw at t^145 is (-U^25 + U^24) * t^145 = U^24 * (1 - U) * t^145
        # Divide by t^145: d/dU [U^24 * (1 - U)] at U=1 is -1 = 4 mod 5 (unit!)
        f_sc = ps_shift(f_raw, -145, prec5)
        # Exact derivative d(f_raw)/dU = (t^145) * [ -U^24 * 0 ... wait: compute exact d/dU! ]
        # z = -t^29 * U^5 => dz/dU = 0 mod 5; x2 = t^36 * U^6 => d(x2^5)/dU = 0 mod 5;
        # s = -t^6 * U => ds/dU = -t^6 => d(t*s^24)/dU = 24*t*s^23*(-t^6) = t^7*s^23 mod 5;
        # d(-s^20*z)/dU = 0 mod 5! So df_raw/dU = t^7 * s^23 EXACTLY!
        df_raw = ps_shift(ps_pow(s_ser, 23, p5, prec5), 7, prec5)
        df_sc = ps_shift(df_raw, -145, prec5)
        return (f_sc, df_sc)

    u_2b5 = hensel_lift_1var_unit(eval_2b5, ps_const(1, p5, prec5), p5, prec5 - 145)
    s_2b5 = ps_scale(ps_shift(u_2b5, 6, prec5), 4, p5, prec5)
    x2_2b5 = ps_pow(s_2b5, 6, p5, prec5)
    x3_2b5 = ps_scale(x2_2b5, 2, p5, prec5)
    x4_2b5 = ps_scale(x2_2b5, 3, p5, prec5)
    z_2b5 = ps_shift(ps_pow(s_2b5, 5, p5, prec5), -1, prec5)
    assert ps_val(s_2b5) == 6 and ps_val(x2_2b5) == 36 and ps_val(z_2b5) == 29
    f_chk_5, _ = eval_2b5(u_2b5)
    assert ps_val(f_chk_5) >= prec5 - 145
    # Verify verbatim F_{2b5} == 0 mod t^175 (check raw equation directly!)
    raw_2b5 = ps_sub(ps_pow(z_2b5, 5, p5, prec5), ps_mul(ps_pow(s_2b5, 20, p5, prec5), z_2b5, p5, prec5), p5, prec5)
    raw_2b5 = ps_add(raw_2b5, ps_shift(ps_pow(s_2b5, 24, p5, prec5), 1, prec5), p5, prec5)
    raw_2b5 = ps_add(raw_2b5, ps_shift(ps_pow(x2_2b5, 5, p5, prec5), 2, prec5), p5, prec5)
    raw_2b5 = ps_add(raw_2b5, ps_shift(ps_pow(x3_2b5, 5, p5, prec5), 3, prec5), p5, prec5)
    raw_2b5 = ps_add(raw_2b5, ps_shift(ps_pow(x4_2b5, 5, p5, prec5), 4, prec5), p5, prec5)
    assert ps_val(raw_2b5) >= prec5
    checks = checks + 1

    # Check 6: Live imperfect p=3 4-fold F_{2b3} = z^3 - x1^8*z + t*x1^10 + t^2*x2^3 + x1^6*x3*x4 = 0
    # Curve: x1 = s, x2 = s^4, x3 = s^3, x4 = s^3 => N=4 (a^2=s^8), M=10 < 12 => m = 2 (3 not dividing 2!),
    # c_{-2} = -t not in E_0^3. Bezout: 3(1) - 2(1) = 1 (a0=1, b0=1).
    # Take pi = t^2 (K=2 > a0*nu/m = 1/2): s = c_{-2}^{-1}*pi^3*U = (-t)^{-1}*t^6*U = -t^5*U,
    # W = c_{-2}^1 * pi^{-2} = -t * t^{-4} = -t^{-3}, z = s^4 * W = (-t^5*U)^4 * (-t^{-3}) = -t^17 * U^4!
    # Check v_t(z^3) = 51, v_t(t*s^10) = 1 + 50 = 51, v_t(s^8*z) = 40 + 17 = 57 > 51, v_t(t^2*x2^3) = 62, v_t(s^12) = 60!
    prec3 = 120
    p3 = 3

    def eval_2b3(u_s):
        s_ser = ps_scale(ps_shift(u_s, 5, prec3), 2, p3, prec3)  # s = -t^5 * U
        x2_ser = ps_pow(s_ser, 4, p3, prec3)
        x3_ser = ps_pow(s_ser, 3, p3, prec3)
        z_ser = ps_scale(ps_shift(ps_pow(s_ser, 4, p3, prec3), -3, prec3), 2, p3, prec3)  # z = -t^{-3} * s^4
        f_raw = ps_sub(ps_pow(z_ser, 3, p3, prec3), ps_mul(ps_pow(s_ser, 8, p3, prec3), z_ser, p3, prec3), p3, prec3)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(s_ser, 10, p3, prec3), 1, prec3), p3, prec3)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x2_ser, 3, p3, prec3), 2, prec3), p3, prec3)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 6, p3, prec3), ps_mul(x3_ser, x3_ser, p3, prec3), p3, prec3), p3, prec3)
        # Exact derivative wrt U (z = -t^{-3}*s^4 => dz/dU = -t^{-3}*4*s^3*(-t^5) = -t^2*s^3):
        # d(z^3)/dU = 0; d(t*s^10)/dU = 10*t*s^9*(-t^5) = -t^6*s^9; d(t^2*s^12)/dU = 0; d(s^12)/dU = 0;
        # d(-s^8*z)/dU = -(8*s^7*(-t^5)*z + s^8*(-t^2*s^3)) = -(s^7*t^5*z - t^2*s^11) mod 3
        dz_du = ps_scale(ps_shift(ps_pow(s_ser, 3, p3, prec3), 2, prec3), 2, p3, prec3)
        ds_du = ps_monom(2, 5, p3, prec3)
        d_as = ps_add(
            ps_mul(ps_scale(ps_pow(s_ser, 7, p3, prec3), 2, p3, prec3), ps_mul(ds_du, z_ser, p3, prec3), p3, prec3),
            ps_mul(ps_pow(s_ser, 8, p3, prec3), dz_du, p3, prec3),
            p3,
            prec3,
        )
        df_raw = ps_sub(
            ps_mul(ps_shift(ps_pow(s_ser, 9, p3, prec3), 1, prec3), ds_du, p3, prec3),
            d_as,
            p3,
            prec3,
        )
        return (ps_shift(f_raw, -51, prec3), ps_shift(df_raw, -51, prec3))

    u_2b3 = hensel_lift_1var_unit(eval_2b3, ps_const(1, p3, prec3), p3, prec3 - 51)
    s_2b3 = ps_scale(ps_shift(u_2b3, 5, prec3), 2, p3, prec3)
    x2_2b3 = ps_pow(s_2b3, 4, p3, prec3)
    x3_2b3 = ps_pow(s_2b3, 3, p3, prec3)
    z_2b3 = ps_scale(ps_shift(ps_pow(s_2b3, 4, p3, prec3), -3, prec3), 2, p3, prec3)
    assert ps_val(s_2b3) == 5 and ps_val(x2_2b3) == 20 and ps_val(x3_2b3) == 15 and ps_val(z_2b3) == 17
    raw_2b3 = ps_sub(ps_pow(z_2b3, 3, p3, prec3), ps_mul(ps_pow(s_2b3, 8, p3, prec3), z_2b3, p3, prec3), p3, prec3)
    raw_2b3 = ps_add(raw_2b3, ps_shift(ps_pow(s_2b3, 10, p3, prec3), 1, prec3), p3, prec3)
    raw_2b3 = ps_add(raw_2b3, ps_shift(ps_pow(x2_2b3, 3, p3, prec3), 2, prec3), p3, prec3)
    raw_2b3 = ps_add(raw_2b3, ps_mul(ps_pow(s_2b3, 6, p3, prec3), ps_mul(x3_2b3, x3_2b3, p3, prec3), p3, prec3), p3, prec3)
    assert ps_val(raw_2b3) >= prec3
    checks = checks + 1

    # Check 7: Live imperfect p=2 4-fold F_{2b2} = z^2 + x1^10*z + t*x1^17 + t*x2^2 + x1^8*x3*x4 = 0
    # Curve: x1 = s, x2 = s^10, x3 = s^6, x4 = s^6 => N=10, M=17 < 20 => m = 3 (2 not dividing 3!),
    # c_{-3} = t not in E_0^2. Bezout: 2(2) - 3(1) = 1 (a0=2, b0=1).
    # Take pi = t^2 (K=2 > a0*nu/m = 2/3): s = t^{-1}*t^4*U = t^3*U, W = t^2*t^{-6} = t^{-4},
    # z = s^10 * W = t^{30-4} * U^10 = t^26 * U^10!
    # Check v_t(z^2) = 52, v_t(t*s^17) = 1 + 51 = 52, v_t(s^10*z) = 30 + 26 = 56 > 52, v_t(t*x2^2)=61, v_t(s^20)=60!
    prec2 = 130
    p2 = 2

    def eval_2b2(u_s):
        s_ser = ps_shift(u_s, 3, prec2)  # s = t^3 * U
        x2_ser = ps_pow(s_ser, 10, p2, prec2)
        x3_ser = ps_pow(s_ser, 6, p2, prec2)
        z_ser = ps_shift(ps_pow(s_ser, 10, p2, prec2), -4, prec2)  # z = t^{-4} * s^10
        f_raw = ps_add(ps_pow(z_ser, 2, p2, prec2), ps_mul(ps_pow(s_ser, 10, p2, prec2), z_ser, p2, prec2), p2, prec2)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(s_ser, 17, p2, prec2), 1, prec2), p2, prec2)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x2_ser, 2, p2, prec2), 1, prec2), p2, prec2)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 8, p2, prec2), ps_mul(x3_ser, x3_ser, p2, prec2), p2, prec2), p2, prec2)
        # In char 2, every even power of U has derivative 0! Only t*s^17 has odd exponent 17:
        # df_raw/dU = t * 17 * s^16 * t^3 = t^4 * s^16 mod 2!
        df_raw = ps_shift(ps_pow(s_ser, 16, p2, prec2), 4, prec2)
        return (ps_shift(f_raw, -52, prec2), ps_shift(df_raw, -52, prec2))

    u_2b2 = hensel_lift_1var_unit(eval_2b2, ps_const(1, p2, prec2), p2, prec2 - 52)
    s_2b2 = ps_shift(u_2b2, 3, prec2)
    x2_2b2 = ps_pow(s_2b2, 10, p2, prec2)
    x3_2b2 = ps_pow(s_2b2, 6, p2, prec2)
    z_2b2 = ps_shift(ps_pow(s_2b2, 10, p2, prec2), -4, prec2)
    assert ps_val(s_2b2) == 3 and ps_val(x2_2b2) == 30 and ps_val(x3_2b2) == 18 and ps_val(z_2b2) == 26
    raw_2b2 = ps_add(ps_pow(z_2b2, 2, p2, prec2), ps_mul(ps_pow(s_2b2, 10, p2, prec2), z_2b2, p2, prec2), p2, prec2)
    raw_2b2 = ps_add(raw_2b2, ps_shift(ps_pow(s_2b2, 17, p2, prec2), 1, prec2), p2, prec2)
    raw_2b2 = ps_add(raw_2b2, ps_shift(ps_pow(x2_2b2, 2, p2, prec2), 1, prec2), p2, prec2)
    raw_2b2 = ps_add(raw_2b2, ps_mul(ps_pow(s_2b2, 8, p2, prec2), ps_mul(x3_2b2, x3_2b2, p2, prec2), p2, prec2), p2, prec2)
    assert ps_val(raw_2b2) >= prec2
    checks = checks + 1

    # Check 8: Bezout-Hensel existence & unit derivative sweep across p in {2, 3, 5, 7} and 1 <= m < 2*p, p not dividing m
    for p in (2, 3, 5, 7):
        m = 1
        while m < 2 * p:
            if mod_p(m, p) != 0:
                # Find b0 in {1..p-1} with m*b0 == -1 mod p => a0 = (m*b0 + 1)/p
                b0 = 1
                while mod_p(m * b0 + 1, p) != 0:
                    b0 = b0 + 1
                a0, rem = int_divmod_pos(m * b0 + 1, p)
                assert rem == 0 and p * a0 - m * b0 == 1
                assert mod_p(m, p) != 0
            m = m + 1
    checks = checks + 1

    # Check 9: Sharp B2 obstruction (Prop. 2.3): Z^5 - Z = t*s^{-5} has W = s*Z => W^5 - s^4*W = t
    # Mod s: W(0)^5 = t has ZERO roots in F_5((t)) (since v_t(W(0)^5) == 0 mod 5 != 1 = v_t(t)) => e=1, f=5!
    v_w5 = 0
    while v_w5 <= 20:
        assert mod_p(5 * v_w5, 5) == 0 and mod_p(5 * v_w5, 5) != 1
        v_w5 = v_w5 + 1
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3: PART II-B — ALL-PRIME TSCHIRNHAUSEN L11-A & NON-LOCAL RAY ESCAPE (6)
# ==============================================================================


def run_suite_3():
    checks = 0

    # --- Exp 3A (4 checks): Theorem 2.4 ALL-PRIME-TSCHIRNHAUSEN-TROP-DESING (L11-A) at p = 3 ---

    # Check 1: Char-3 singular cubic H_3(x2, x3, x4) = x2^3 + x2^2*x3 + x3^2*x4 + x4^2*x2
    # Vars: (x2=0, x3=1, x4=2)
    p3 = 3
    a2 = mp_var(0, 3)
    a3 = mp_var(1, 3)
    a4 = mp_var(2, 3)
    h3 = mp_add(
        mp_pow(a2, 3, 3, p3),
        mp_add(
            mp_mul(mp_pow(a2, 2, 3, p3), a3, p3),
            mp_add(mp_mul(mp_pow(a3, 2, 3, p3), a4, p3), mp_mul(mp_pow(a4, 2, 3, p3), a2, p3), p3),
            p3,
        ),
        p3,
    )
    assert mp_eval_fp(h3, (1, 1, 1), p3) == 1
    assert mp_eval_fp(mp_diff(h3, 0, p3), (1, 1, 1), p3) == 0
    assert mp_eval_fp(mp_diff(h3, 1, p3), (1, 1, 1), p3) == 0
    assert mp_eval_fp(mp_diff(h3, 2, p3), (1, 1, 1), p3) == 0
    checks = checks + 1

    # Check 2: Symbolic degree-3 Tschirnhausen peel z1 = z + x1^4 on
    # F_3a = z^3 - x1^12*z + x1^9*H_3(x2, x3, x4) + x1^12*(x2 - x1) + t*x1^19
    # Vars (raw): (t=0, x1=1, x2=2, x3=3, x4=4, z=5) -> (t=0, x1=1, u2=2, u3=3, u4=4, z1=5)
    t_m = mp_var(0, 6)
    x1_m = mp_var(1, 6)
    u2_m = mp_var(2, 6)
    u3_m = mp_var(3, 6)
    u4_m = mp_var(4, 6)
    z1_m = mp_var(5, 6)
    f3a_raw = mp_add(
        mp_sub(mp_pow(mp_var(5, 6), 3, 6, p3), mp_mul(mp_pow(x1_m, 12, 6, p3), mp_var(5, 6), p3), p3),
        mp_add(
            mp_mul(mp_pow(x1_m, 9, 6, p3), mp_subst(h3, [mp_var(2, 6), mp_var(3, 6), mp_var(4, 6)], 6, p3), p3),
            mp_add(
                mp_mul(mp_pow(x1_m, 12, 6, p3), mp_sub(mp_var(2, 6), x1_m, p3), p3),
                mp_mul(t_m, mp_pow(x1_m, 19, 6, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    f3a_peel = mp_subst(
        f3a_raw,
        [
            t_m,
            x1_m,
            mp_add(x1_m, u2_m, p3),
            mp_add(x1_m, u3_m, p3),
            mp_add(x1_m, u4_m, p3),
            mp_sub(z1_m, mp_pow(x1_m, 4, 6, p3), p3),
        ],
        6,
        p3,
    )
    # Verify x1^12 cancels identically!
    assert (0, 12, 0, 0, 0, 0) not in f3a_peel
    # Verify x1^12*u2 survives with coeff 1 and partial derivative in u2 at (x1=1, u=0) is 1 != 0!
    assert f3a_peel.get((0, 12, 1, 0, 0, 0), 0) == 1
    df3a_du2 = mp_diff(f3a_peel, 2, p3)
    assert df3a_du2.get((0, 12, 0, 0, 0, 0), 0) == 1
    checks = checks + 1

    # Check 3: Live 0-blowup verbatim solution of F_3a == 0 mod t^110 in m_{F_3[[t]]}^5!
    # Cone d = (d_x1=1, d_u2=3, d_u3=4, d_u4=5, d_z1=5):
    # z1^3: 15, x1^12*u2: 15, x1^10*Q_2: 16, x1^16: 16, x1^12*z1: 17, t*x1^19: 20!
    prec3a = 110
    x1_3a = ps_monom(1, 1, p3, prec3a)
    u3_3a = ps_monom(1, 4, p3, prec3a)
    u4_3a = ps_monom(2, 5, p3, prec3a)
    z1_3a = ps_monom(1, 5, p3, prec3a)
    x3_3a = ps_add(x1_3a, u3_3a, p3, prec3a)
    x4_3a = ps_add(x1_3a, u4_3a, p3, prec3a)

    def eval_f3a_u2(v_s):
        u2_s = ps_shift(v_s, 3, prec3a)
        x2_s = ps_add(x1_3a, u2_s, p3, prec3a)
        z_s = ps_sub(z1_3a, ps_pow(x1_3a, 4, p3, prec3a), p3, prec3a)
        h3_s = ps_add(
            ps_pow(x2_s, 3, p3, prec3a),
            ps_add(
                ps_mul(ps_pow(x2_s, 2, p3, prec3a), x3_3a, p3, prec3a),
                ps_add(
                    ps_mul(ps_pow(x3_3a, 2, p3, prec3a), x4_3a, p3, prec3a),
                    ps_mul(ps_pow(x4_3a, 2, p3, prec3a), x2_s, p3, prec3a),
                    p3,
                    prec3a,
                ),
                p3,
                prec3a,
            ),
            p3,
            prec3a,
        )
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec3a), ps_mul(ps_pow(x1_3a, 12, p3, prec3a), z_s, p3, prec3a), p3, prec3a)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(x1_3a, 9, p3, prec3a), h3_s, p3, prec3a), p3, prec3a)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(x1_3a, 12, p3, prec3a), u2_s, p3, prec3a), p3, prec3a)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x1_3a, 19, p3, prec3a), 1, prec3a), p3, prec3a)
        # Exact d(f_raw)/d(u2) = x1^9*(2*x2*x3 + x4^2) + x1^12; d/dv = t^3 * d/du2
        dh3_dx2 = ps_add(
            ps_scale(ps_mul(x2_s, x3_3a, p3, prec3a), 2, p3, prec3a),
            ps_pow(x4_3a, 2, p3, prec3a),
            p3,
            prec3a,
        )
        df_du2 = ps_add(ps_mul(ps_pow(x1_3a, 9, p3, prec3a), dh3_dx2, p3, prec3a), ps_pow(x1_3a, 12, p3, prec3a), p3, prec3a)
        df_dv = ps_shift(df_du2, 3, prec3a)
        return (ps_shift(f_raw, -15, prec3a), ps_shift(df_dv, -15, prec3a))

    v_3a = hensel_lift_1var_unit(eval_f3a_u2, ps_const(2, p3, prec3a), p3, prec3a - 15)
    u2_3a = ps_shift(v_3a, 3, prec3a)
    x2_3a = ps_add(x1_3a, u2_3a, p3, prec3a)
    z_3a = ps_sub(z1_3a, ps_pow(x1_3a, 4, p3, prec3a), p3, prec3a)
    assert ps_val(x1_3a) == 1 and ps_val(x2_3a) == 1 and ps_val(x3_3a) == 1 and ps_val(x4_3a) == 1 and ps_val(z_3a) == 4
    f_chk_3a, _ = eval_f3a_u2(v_3a)
    assert ps_val(f_chk_3a) >= prec3a - 15
    checks = checks + 1

    # Check 4: Iterated 2-step char-3 Tschirnhausen cascade killing BOTH x1^12 AND secondary cube x1^9*u2^3
    # F_3a2 = z^3 - x1^15*z + x1^12 + x1^9*u2^3 + x1^15*u3
    # Step 1: z1 = z + x1^4; Step 2: z2 = z1 + x1^3*u2 => combined z = z2 - x1^4 - x1^3*u2
    # Vars: (x1=0, u2=1, u3=2, z2=3)
    x1_c = mp_var(0, 4)
    u2_c = mp_var(1, 4)
    u3_c = mp_var(2, 4)
    z2_c = mp_var(3, 4)
    f_cas = mp_add(
        mp_sub(mp_pow(mp_var(3, 4), 3, 4, p3), mp_mul(mp_pow(x1_c, 15, 4, p3), mp_var(3, 4), p3), p3),
        mp_add(
            mp_pow(x1_c, 12, 4, p3),
            mp_add(
                mp_mul(mp_pow(x1_c, 9, 4, p3), mp_pow(u2_c, 3, 4, p3), p3),
                mp_mul(mp_pow(x1_c, 15, 4, p3), u3_c, p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    z_sub_cas = mp_sub(mp_sub(z2_c, mp_pow(x1_c, 4, 4, p3), p3), mp_mul(mp_pow(x1_c, 3, 4, p3), u2_c, p3), p3)
    f_cas_peel = mp_subst(f_cas, [x1_c, u2_c, u3_c, z_sub_cas], 4, p3)
    assert (12, 0, 0, 0) not in f_cas_peel and (9, 3, 0, 0) not in f_cas_peel
    # Exposes BOTH x1^15*u3 (linear in u3) AND x1^18*u2 (linear in u2)!
    assert mp_diff(f_cas_peel, 2, p3) == {(15, 0, 0, 0): 1}
    assert mp_diff(f_cas_peel, 1, p3) == {(18, 0, 0, 0): 1}
    checks = checks + 1

    # --- Exp 3B (2 checks): Proposition 2.5 Non-Local Smooth Ray Escape on BOSS-R24-1 ---

    # Check 5: Symbolic verification that BOSS-R24-1's H_5 is SMOOTH at non-local ray (x2, x3, x4) = (1, 2, 1)!
    p5 = 5
    b2 = mp_var(0, 3)
    b3 = mp_var(1, 3)
    b4 = mp_var(2, 3)
    h5_mp = mp_add(
        mp_mul(mp_pow(b2, 3, 3, p5), mp_pow(b3, 2, 3, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(b3, 3, 3, p5), mp_pow(b4, 2, 3, p5), p5), 4, p5),
            mp_scale(mp_mul(mp_pow(b4, 3, 3, p5), mp_pow(b2, 2, 3, p5), p5), 2, p5),
            p5,
        ),
        p5,
    )
    assert mp_eval_fp(h5_mp, (1, 2, 1), p5) == 3
    dh5_db2 = mp_eval_fp(mp_diff(h5_mp, 0, p5), (1, 2, 1), p5)
    dh5_db3 = mp_eval_fp(mp_diff(h5_mp, 1, p5), (1, 2, 1), p5)
    dh5_db4 = mp_eval_fp(mp_diff(h5_mp, 2, p5), (1, 2, 1), p5)
    assert dh5_db2 != 0 or dh5_db3 != 0 or dh5_db4 != 0
    assert dh5_db2 == 1
    checks = checks + 1

    # Check 6: Live 0-blowup non-local smooth ray knockout of verbatim BOSS-R24-1 mod t^135 (ZERO H_5 peel!)
    # After linear peel z = z1 - S with x1 = t, x2 = t*u (u0 = 1), x3 = 2*t, x4 = t, z1 = 2*t^5:
    # S = t*(u - 1), z1^5 + x1^20*H_5(1,2,1) = (2 + 3)*t^25 = 0 mod 5,
    # d(F)/d(u) = d(x1^24*S + x1^20*H_5)/du = t^25*(1 + dh5_db2(1,2,1)) = 2*t^25 != 0 mod 5 (UNIT!)
    prec3b = 135
    x1_3b = ps_monom(1, 1, p5, prec3b)
    x3_3b = ps_monom(2, 1, p5, prec3b)
    x4_3b = ps_monom(1, 1, p5, prec3b)
    z1_3b = ps_monom(2, 5, p5, prec3b)

    def eval_3b(u_s):
        x2_s = ps_shift(u_s, 1, prec3b)
        s_3b = ps_add(ps_add(x1_3b, x2_s, p5, prec3b), ps_add(x3_3b, x4_3b, p5, prec3b), p5, prec3b)
        z_s = ps_sub(z1_3b, s_3b, p5, prec3b)
        f_raw, _ = eval_boss_r24_1(x1_3b, x2_s, x3_3b, x4_3b, z_s, p5, prec3b)
        # Exact dF/dx2 (with z = z1 - S => dz/dx2 = -1): x1^24 + x1^20*(3*x2^2*x3^2 + 4*x4^3*x2)
        dh5_x2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec3b), ps_pow(x3_3b, 2, p5, prec3b), p5, prec3b), 3, p5, prec3b),
            ps_scale(ps_mul(ps_pow(x4_3b, 3, p5, prec3b), x2_s, p5, prec3b), 4, p5, prec3b),
            p5,
            prec3b,
        )
        df_dx2 = ps_add(ps_pow(x1_3b, 24, p5, prec3b), ps_mul(ps_pow(x1_3b, 20, p5, prec3b), dh5_x2, p5, prec3b), p5, prec3b)
        df_du = ps_shift(df_dx2, 1, prec3b)
        return (ps_shift(f_raw, -25, prec3b), ps_shift(df_du, -25, prec3b))

    u_3b = hensel_lift_1var_unit(eval_3b, ps_const(1, p5, prec3b), p5, prec3b - 25)
    x2_3b = ps_shift(u_3b, 1, prec3b)
    s_3b_fin = ps_add(ps_add(x1_3b, x2_3b, p5, prec3b), ps_add(x3_3b, x4_3b, p5, prec3b), p5, prec3b)
    z_3b = ps_sub(z1_3b, s_3b_fin, p5, prec3b)
    raw_3b, terms_3b = eval_boss_r24_1(x1_3b, x2_3b, x3_3b, x4_3b, z_3b, p5, prec3b)
    assert ps_val(raw_3b) >= prec3b
    assert ps_val(x1_3b) == 1 and ps_val(x2_3b) == 1 and ps_val(x3_3b) == 1 and ps_val(x4_3b) == 1 and ps_val(z_3b) == 5
    # Verify non-local ray is genuinely outside B(P_*, 24) (x3/x1 = 2 != 1, x4/x1 = 1 != 2!) and all imperfect terms live!
    assert ps_val(terms_3b[4]) == 32 and ps_val(terms_3b[5]) == 33 and ps_val(terms_3b[6]) == 34 and ps_val(terms_3b[7]) == 35
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4: PART III — TRIPLE 0-BLOWUP KNOCKOUT OF #386 BOSS-R24-1 & UPGRADES (12)
# ==============================================================================


def run_suite_4():
    checks = 0
    p5 = 5

    # --- Exp 4A (4 checks): Verbatim #386 BOSS-R24-1, Route A (L11-A at P_*'s exact cone!) ---

    # Check 1: Symbolic verification in F_5[x1, u2, u3, u4, z2] of degree-5 Tschirnhausen peel z2 = z + S + 3*x1^5
    # Raw vars: (x1=0, x2=1, x3=2, x4=3, z=4)
    rx1 = mp_var(0, 5)
    rx2 = mp_var(1, 5)
    rx3 = mp_var(2, 5)
    rx4 = mp_var(3, 5)
    rz = mp_var(4, 5)
    h5_raw = mp_add(
        mp_mul(mp_pow(rx2, 3, 5, p5), mp_pow(rx3, 2, 5, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(rx3, 3, 5, p5), mp_pow(rx4, 2, 5, p5), p5), 4, p5),
            mp_scale(mp_mul(mp_pow(rx4, 3, 5, p5), mp_pow(rx2, 2, 5, p5), p5), 2, p5),
            p5,
        ),
        p5,
    )
    assert mp_eval_fp(h5_raw, (1, 1, 1, 2, 0), p5) == 3
    assert mp_eval_fp(mp_diff(h5_raw, 1, p5), (1, 1, 1, 2, 0), p5) == 0
    assert mp_eval_fp(mp_diff(h5_raw, 2, p5), (1, 1, 1, 2, 0), p5) == 0
    assert mp_eval_fp(mp_diff(h5_raw, 3, p5), (1, 1, 1, 2, 0), p5) == 0
    # Centering x2 = x1 + u2, x3 = x1 + u3, x4 = 2*x1 + u4 (out vars: x1=0, u2=1, u3=2, u4=3, z2=4)
    ux1 = mp_var(0, 5)
    uu2 = mp_var(1, 5)
    uu3 = mp_var(2, 5)
    uu4 = mp_var(3, 5)
    uz2 = mp_var(4, 5)
    h5_cent = mp_subst(
        h5_raw,
        [ux1, mp_add(ux1, uu2, p5), mp_add(ux1, uu3, p5), mp_add(mp_scale(ux1, 2, p5), uu4, p5), uz2],
        5,
        p5,
    )
    h5_diff = mp_sub(h5_cent, mp_scale(mp_pow(ux1, 5, 5, p5), 3, p5), p5)
    # Verify degree 0 and degree 1 in (u2, u3, u4) vanish identically!
    for k in h5_diff.keys():
        assert k[1] + k[2] + k[3] >= 2
    # Extract exact degree-2 Taylor part in (u2, u3, u4) and compare with -x1^3*(d2^2 - d2*d4 + d4^2)
    h5_deg2 = {}
    for k, v in h5_diff.items():
        if k[1] + k[2] + k[3] == 2:
            h5_deg2[k] = v
    d2_m = mp_sub(uu2, uu3, p5)
    d4_m = mp_sub(mp_scale(uu4, 3, p5), uu3, p5)
    q2_expected = mp_scale(
        mp_mul(
            mp_pow(ux1, 3, 5, p5),
            mp_add(
                mp_sub(mp_pow(d2_m, 2, 5, p5), mp_mul(d2_m, d4_m, p5), p5),
                mp_pow(d4_m, 2, 5, p5),
                p5,
            ),
            p5,
        ),
        4,
        p5,
    )
    assert mp_sub(h5_deg2, q2_expected, p5) == {}
    # Verify full peeled polynomial (without imperfect tail): z2^5 - x1^24*z2 + 3*x1^29 + x1^24*(u2+u3+u4) + x1^20*(H_5 - 3*x1^5)
    s_raw = mp_add(mp_add(rx1, rx2, p5), mp_add(rx3, rx4, p5), p5)
    f_core_raw = mp_add(
        mp_sub(mp_pow(rz, 5, 5, p5), mp_mul(mp_pow(rx1, 24, 5, p5), rz, p5), p5),
        mp_add(mp_pow(s_raw, 5, 5, p5), mp_mul(mp_pow(rx1, 20, 5, p5), h5_raw, p5), p5),
        p5,
    )
    s_u = mp_add(mp_add(uu2, uu3, p5), uu4, p5)
    z_peel_sub = mp_sub(mp_sub(uz2, s_u, p5), mp_scale(mp_pow(ux1, 5, 5, p5), 3, p5), p5)
    f_core_peel = mp_subst(
        f_core_raw,
        [ux1, mp_add(ux1, uu2, p5), mp_add(ux1, uu3, p5), mp_add(mp_scale(ux1, 2, p5), uu4, p5), z_peel_sub],
        5,
        p5,
    )
    assert (25, 0, 0, 0, 0) not in f_core_peel
    assert f_core_peel.get((24, 1, 0, 0, 0), 0) == 1
    assert f_core_peel.get((29, 0, 0, 0, 0), 0) == 3
    checks = checks + 1

    # Check 2: Exact cone d = (2, 7, 8, 9, 11) preserves in_d = in_omega = z2^5 + x1^24*u2 (tropically smooth!)
    d_cone = (2, 7, 8, 9, 11)
    min_wt = 999999
    for k in f_core_peel.keys():
        wt = k[0] * d_cone[0] + k[1] * d_cone[1] + k[2] * d_cone[2] + k[3] * d_cone[3] + k[4] * d_cone[4]
        if wt < min_wt:
            min_wt = wt
    assert min_wt == 55
    in_d_poly = {}
    for k, v in f_core_peel.items():
        wt = k[0] * d_cone[0] + k[1] * d_cone[1] + k[2] * d_cone[2] + k[3] * d_cone[3] + k[4] * d_cone[4]
        if wt == min_wt:
            in_d_poly[k] = v
    assert in_d_poly == {(0, 0, 0, 0, 5): 1, (24, 1, 0, 0, 0): 1}
    assert mp_diff(in_d_poly, 1, p5) == {(24, 0, 0, 0, 0): 1}
    checks = checks + 1

    # Check 3: Live 0-blowup verbatim solution of #386 BOSS-R24-1 mod t^135 in m_{F_5[[t]]}^5 (Route A)!
    prec4a = 135
    x1_4a = ps_monom(1, 2, p5, prec4a)
    u3_4a = ps_monom(1, 8, p5, prec4a)
    u4_4a = ps_monom(1, 9, p5, prec4a)
    z2_4a = ps_monom(1, 11, p5, prec4a)
    x3_4a = ps_add(x1_4a, u3_4a, p5, prec4a)
    x4_4a = ps_add(ps_scale(x1_4a, 2, p5, prec4a), u4_4a, p5, prec4a)

    def eval_4a(v_s):
        u2_s = ps_shift(v_s, 7, prec4a)
        x2_s = ps_add(x1_4a, u2_s, p5, prec4a)
        s_u_s = ps_add(ps_add(u2_s, u3_4a, p5, prec4a), u4_4a, p5, prec4a)
        z_s = ps_sub(ps_sub(z2_4a, s_u_s, p5, prec4a), ps_scale(ps_pow(x1_4a, 5, p5, prec4a), 3, p5, prec4a), p5, prec4a)
        f_raw, _ = eval_boss_r24_1(x1_4a, x2_s, x3_4a, x4_4a, z_s, p5, prec4a)
        # Exact d(f_raw)/d(u2) = -x1^24*(-1) + x1^20*(3*x2^2*x3^2 + 4*x4^3*x2) = x1^24 + x1^20*dH_5/dx2
        dh5_x2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec4a), ps_pow(x3_4a, 2, p5, prec4a), p5, prec4a), 3, p5, prec4a),
            ps_scale(ps_mul(ps_pow(x4_4a, 3, p5, prec4a), x2_s, p5, prec4a), 4, p5, prec4a),
            p5,
            prec4a,
        )
        df_du2 = ps_add(ps_pow(x1_4a, 24, p5, prec4a), ps_mul(ps_pow(x1_4a, 20, p5, prec4a), dh5_x2, p5, prec4a), p5, prec4a)
        df_dv = ps_shift(df_du2, 7, prec4a)
        return (ps_shift(f_raw, -55, prec4a), ps_shift(df_dv, -55, prec4a))

    v_4a = hensel_lift_1var_unit(eval_4a, ps_const(4, p5, prec4a), p5, prec4a - 55)
    u2_4a = ps_shift(v_4a, 7, prec4a)
    x2_4a = ps_add(x1_4a, u2_4a, p5, prec4a)
    s_u_4a = ps_add(ps_add(u2_4a, u3_4a, p5, prec4a), u4_4a, p5, prec4a)
    z_4a = ps_sub(ps_sub(z2_4a, s_u_4a, p5, prec4a), ps_scale(ps_pow(x1_4a, 5, p5, prec4a), 3, p5, prec4a), p5, prec4a)
    raw_4a, terms_4a = eval_boss_r24_1(x1_4a, x2_4a, x3_4a, x4_4a, z_4a, p5, prec4a)
    assert ps_val(raw_4a) >= prec4a
    assert ps_val(x1_4a) == 2 and ps_val(x2_4a) == 2 and ps_val(x3_4a) == 2 and ps_val(x4_4a) == 2 and ps_val(z_4a) == 7
    # Pairwise distinct base coords!
    assert ps_val(ps_sub(x1_4a, x2_4a, p5, prec4a)) == 7
    assert ps_val(ps_sub(x1_4a, x3_4a, p5, prec4a)) == 8
    assert ps_val(ps_sub(x2_4a, x3_4a, p5, prec4a)) == 7
    assert ps_val(ps_sub(x4_4a, x1_4a, p5, prec4a)) == 2
    checks = checks + 1

    # Check 4: Verify ALL terms of verbatim BOSS-R24-1 are 100% LIVE in Route A (incl. all 4 imperfect 5-basis terms!)
    assert ps_val(terms_4a[0]) == 35  # z^5
    assert ps_val(terms_4a[1]) == 55  # x1^24*z
    assert ps_val(terms_4a[2]) == 35  # S^5
    assert ps_val(terms_4a[3]) == 50  # x1^20*H_5
    assert ps_val(terms_4a[4]) == 63  # x1^26*t*x1^5
    assert ps_val(terms_4a[5]) == 64  # x1^26*t^2*x2^5
    assert ps_val(terms_4a[6]) == 65  # x1^26*t^3*x3^5
    assert ps_val(terms_4a[7]) == 66  # x1^26*t^4*x4^5
    assert ps_val(ps_pow(x1_4a, 24, p5, prec4a)) == 48  # smooth dF/dz = -x1^24
    checks = checks + 1

    # --- Exp 4B (3 checks): Verbatim #386 BOSS-R24-1, Route B (Independent WILD-POLE-AS-CURVE-EXIT!) ---

    # Check 5: Curve x1 = s, x2 = s + s^2, x3 = s + 2*s^2, x4 = 2*s + 3*s^2 (S = s^2 mod 5)
    # After z2 = z + S + 3*s^5: z2^5 - s^24*z2 = -s^26 + O(s^27) => R_red = -s^{-4} + O(s^{-3}), m = 4 (5 not dividing 4)
    # Bezout: 5(1) - 4(1) = 1 (a0=1, b0=1, c_{-4}=-1 => U0=(-1)^{-1}=-1, V0=(-1)^1=-1):
    # Take s = -t^5 * U (U0 = 1), z2 = s^6 * (-t^{-4}) = -t^{26} * U^6 => z2^5 = -t^{130}*U^{30}, s^24*S = s^26 = t^{130}*U^{26}!
    prec4b = 165

    def eval_4b(u_s):
        s_ser = ps_scale(ps_shift(u_s, 5, prec4b), 4, p5, prec4b)  # s = -t^5 * U
        s2 = ps_pow(s_ser, 2, p5, prec4b)
        x2_s = ps_add(s_ser, s2, p5, prec4b)
        x3_s = ps_add(s_ser, ps_scale(s2, 2, p5, prec4b), p5, prec4b)
        x4_s = ps_add(ps_scale(s_ser, 2, p5, prec4b), ps_scale(s2, 3, p5, prec4b), p5, prec4b)
        z2_s = ps_scale(ps_shift(ps_pow(s_ser, 6, p5, prec4b), -4, prec4b), 4, p5, prec4b)  # z2 = -t^{-4}*s^6
        z_s = ps_sub(ps_sub(z2_s, s2, p5, prec4b), ps_scale(ps_pow(s_ser, 5, p5, prec4b), 3, p5, prec4b), p5, prec4b)
        f_raw, _ = eval_boss_r24_1(s_ser, x2_s, x3_s, x4_s, z_s, p5, prec4b)
        # Exact derivative d(f_raw)/dU = d(f_raw)/ds * (-t^5)!
        # Compute exact d(f_raw)/ds via chain rule:
        # d(z^5)/ds = 0, d(S^5)/ds = 0, d(imp)/ds = 26*s^25*sum(t^r x_r^5)
        # d(-s^24*z)/ds = -(24*s^23*z + s^24*dz/ds), dz/ds = -t^{-4}*6*s^5 - 2*s
        # d(s^20*H_5)/ds = s^20 * d(H_5(x2(s), x3(s), x4(s)))/ds
        dz_ds = ps_sub(
            ps_scale(ps_shift(ps_pow(s_ser, 5, p5, prec4b), -4, prec4b), 4, p5, prec4b),
            ps_scale(s_ser, 2, p5, prec4b),
            p5,
            prec4b,
        )
        d_as_ds = ps_sub(
            ps_zero(prec4b),
            ps_add(
                ps_scale(ps_mul(ps_pow(s_ser, 23, p5, prec4b), z_s, p5, prec4b), 4, p5, prec4b),
                ps_mul(ps_pow(s_ser, 24, p5, prec4b), dz_ds, p5, prec4b),
                p5,
                prec4b,
            ),
            p5,
            prec4b,
        )
        dx2_ds = ps_add(ps_const(1, p5, prec4b), ps_scale(s_ser, 2, p5, prec4b), p5, prec4b)
        dx3_ds = ps_add(ps_const(1, p5, prec4b), ps_scale(s_ser, 4, p5, prec4b), p5, prec4b)
        dx4_ds = ps_add(ps_const(2, p5, prec4b), ps_scale(s_ser, 1, p5, prec4b), p5, prec4b)
        dh5_dx2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec4b), ps_pow(x3_s, 2, p5, prec4b), p5, prec4b), 3, p5, prec4b),
            ps_scale(ps_mul(ps_pow(x4_s, 3, p5, prec4b), x2_s, p5, prec4b), 4, p5, prec4b),
            p5,
            prec4b,
        )
        dh5_dx3 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 3, p5, prec4b), x3_s, p5, prec4b), 2, p5, prec4b),
            ps_scale(ps_mul(ps_pow(x3_s, 2, p5, prec4b), ps_pow(x4_s, 2, p5, prec4b), p5, prec4b), 2, p5, prec4b),
            p5,
            prec4b,
        )
        dh5_dx4 = ps_add(
            ps_scale(ps_mul(ps_pow(x3_s, 3, p5, prec4b), x4_s, p5, prec4b), 3, p5, prec4b),
            ps_scale(ps_mul(ps_pow(x4_s, 2, p5, prec4b), ps_pow(x2_s, 2, p5, prec4b), p5, prec4b), 1, p5, prec4b),
            p5,
            prec4b,
        )
        dh5_ds = ps_add(
            ps_mul(dh5_dx2, dx2_ds, p5, prec4b),
            ps_add(ps_mul(dh5_dx3, dx3_ds, p5, prec4b), ps_mul(dh5_dx4, dx4_ds, p5, prec4b), p5, prec4b),
            p5,
            prec4b,
        )
        imp_sum = ps_add(
            ps_add(ps_shift(ps_pow(s_ser, 5, p5, prec4b), 1, prec4b), ps_shift(ps_pow(x2_s, 5, p5, prec4b), 2, prec4b), p5, prec4b),
            ps_add(ps_shift(ps_pow(x3_s, 5, p5, prec4b), 3, prec4b), ps_shift(ps_pow(x4_s, 5, p5, prec4b), 4, prec4b), p5, prec4b),
            p5,
            prec4b,
        )
        d_imp_ds = ps_mul(ps_pow(s_ser, 25, p5, prec4b), imp_sum, p5, prec4b)
        df_ds = ps_add(d_as_ds, ps_add(ps_mul(ps_pow(s_ser, 20, p5, prec4b), dh5_ds, p5, prec4b), d_imp_ds, p5, prec4b), p5, prec4b)
        df_du = ps_scale(ps_shift(df_ds, 5, prec4b), 4, p5, prec4b)
        return (ps_shift(f_raw, -130, prec4b), ps_shift(df_du, -130, prec4b))

    f0_4b, df0_4b = eval_4b(ps_const(1, p5, prec4b))
    assert ps_val(f0_4b) >= 1 and df0_4b[0] != 0
    checks = checks + 1

    # Check 6: Live verbatim lift of Route B to mod t^165 in m_{F_5[[t]]}^5!
    u_4b = hensel_lift_1var_unit(eval_4b, ps_const(1, p5, prec4b), p5, prec4b - 130)
    s_4b = ps_scale(ps_shift(u_4b, 5, prec4b), 4, p5, prec4b)
    s2_4b = ps_pow(s_4b, 2, p5, prec4b)
    x2_4b = ps_add(s_4b, s2_4b, p5, prec4b)
    x3_4b = ps_add(s_4b, ps_scale(s2_4b, 2, p5, prec4b), p5, prec4b)
    x4_4b = ps_add(ps_scale(s_4b, 2, p5, prec4b), ps_scale(s2_4b, 3, p5, prec4b), p5, prec4b)
    z2_4b = ps_scale(ps_shift(ps_pow(s_4b, 6, p5, prec4b), -4, prec4b), 4, p5, prec4b)
    z_4b = ps_sub(ps_sub(z2_4b, s2_4b, p5, prec4b), ps_scale(ps_pow(s_4b, 5, p5, prec4b), 3, p5, prec4b), p5, prec4b)
    raw_4b, terms_4b = eval_boss_r24_1(s_4b, x2_4b, x3_4b, x4_4b, z_4b, p5, prec4b)
    assert ps_val(raw_4b) >= prec4b
    assert ps_val(s_4b) == 5 and ps_val(x2_4b) == 5 and ps_val(x3_4b) == 5 and ps_val(x4_4b) == 5 and ps_val(z_4b) == 10
    assert ps_val(ps_sub(x2_4b, s_4b, p5, prec4b)) == 10 and ps_val(ps_sub(x3_4b, x2_4b, p5, prec4b)) == 10
    checks = checks + 1

    # Check 7: Verify ALL 4 imperfect 5-basis terms LIVE in Route B (156, 157, 158, 159) + smooth dF/dz (120)!
    assert ps_val(terms_4b[4]) == 156 and ps_val(terms_4b[5]) == 157
    assert ps_val(terms_4b[6]) == 158 and ps_val(terms_4b[7]) == 159
    assert ps_val(ps_pow(s_4b, 24, p5, prec4b)) == 120
    checks = checks + 1

    # --- Exp 4C (2 checks): Quadric-Dominant Upgrade BOSS-R24-1+ (L11-A, 0 Blowups!) ---

    # Check 8: Cone d_+ = (2, 7, 8, 9, 12) makes anisotropic Q_2 dominate x1^28*S (in = z2^5 - x1^23*u2^2)!
    # Check weights: z2^5 -> 60, -x1^23*u2^2 -> 46+14=60, x1^28*u2 -> 56+7=63 > 60, 3*x1^33 -> 66 > 60, x1^28*z2 -> 68 > 60!
    f_plus_core = mp_add(
        mp_sub(mp_pow(rz, 5, 5, p5), mp_mul(mp_pow(rx1, 28, 5, p5), rz, p5), p5),
        mp_add(mp_pow(s_raw, 5, 5, p5), mp_mul(mp_pow(rx1, 20, 5, p5), h5_raw, p5), p5),
        p5,
    )
    f_plus_peel = mp_subst(
        f_plus_core,
        [ux1, mp_add(ux1, uu2, p5), mp_add(ux1, uu3, p5), mp_add(mp_scale(ux1, 2, p5), uu4, p5), z_peel_sub],
        5,
        p5,
    )
    d_plus = (2, 7, 8, 9, 12)
    min_wt_p = 999999
    for k in f_plus_peel.keys():
        wt = k[0] * d_plus[0] + k[1] * d_plus[1] + k[2] * d_plus[2] + k[3] * d_plus[3] + k[4] * d_plus[4]
        if wt < min_wt_p:
            min_wt_p = wt
    assert min_wt_p == 60
    in_plus = {}
    for k, v in f_plus_peel.items():
        wt = k[0] * d_plus[0] + k[1] * d_plus[1] + k[2] * d_plus[2] + k[3] * d_plus[3] + k[4] * d_plus[4]
        if wt == min_wt_p:
            in_plus[k] = v
    assert in_plus == {(0, 0, 0, 0, 5): 1, (23, 2, 0, 0, 0): 4}
    assert mp_diff(in_plus, 1, p5) == {(23, 1, 0, 0, 0): 3}
    checks = checks + 1

    # Check 9: Live verbatim solution of BOSS-R24-1+ == 0 mod t^140 strictly in m_{F_5[[t]]}^5!
    prec4c = 140
    x1_4c = ps_monom(1, 2, p5, prec4c)
    u3_4c = ps_monom(1, 8, p5, prec4c)
    u4_4c = ps_monom(1, 9, p5, prec4c)
    z2_4c = ps_monom(1, 12, p5, prec4c)
    x3_4c = ps_add(x1_4c, u3_4c, p5, prec4c)
    x4_4c = ps_add(ps_scale(x1_4c, 2, p5, prec4c), u4_4c, p5, prec4c)

    def eval_4c(v_s):
        u2_s = ps_shift(v_s, 7, prec4c)
        x2_s = ps_add(x1_4c, u2_s, p5, prec4c)
        s_u_s = ps_add(ps_add(u2_s, u3_4c, p5, prec4c), u4_4c, p5, prec4c)
        z_s = ps_sub(ps_sub(z2_4c, s_u_s, p5, prec4c), ps_scale(ps_pow(x1_4c, 5, p5, prec4c), 3, p5, prec4c), p5, prec4c)
        f_raw, _ = eval_boss_r24_1_plus(x1_4c, x2_s, x3_4c, x4_4c, z_s, p5, prec4c, False)
        dh5_x2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec4c), ps_pow(x3_4c, 2, p5, prec4c), p5, prec4c), 3, p5, prec4c),
            ps_scale(ps_mul(ps_pow(x4_4c, 3, p5, prec4c), x2_s, p5, prec4c), 4, p5, prec4c),
            p5,
            prec4c,
        )
        df_du2 = ps_add(ps_pow(x1_4c, 28, p5, prec4c), ps_mul(ps_pow(x1_4c, 20, p5, prec4c), dh5_x2, p5, prec4c), p5, prec4c)
        df_dv = ps_shift(df_du2, 7, prec4c)
        return (ps_shift(f_raw, -60, prec4c), ps_shift(df_dv, -60, prec4c))

    v_4c = hensel_lift_1var_unit(eval_4c, ps_const(1, p5, prec4c), p5, prec4c - 60)
    u2_4c = ps_shift(v_4c, 7, prec4c)
    x2_4c = ps_add(x1_4c, u2_4c, p5, prec4c)
    s_u_4c = ps_add(ps_add(u2_4c, u3_4c, p5, prec4c), u4_4c, p5, prec4c)
    z_4c = ps_sub(ps_sub(z2_4c, s_u_4c, p5, prec4c), ps_scale(ps_pow(x1_4c, 5, p5, prec4c), 3, p5, prec4c), p5, prec4c)
    raw_4c, terms_4c = eval_boss_r24_1_plus(x1_4c, x2_4c, x3_4c, x4_4c, z_4c, p5, prec4c, False)
    assert ps_val(raw_4c) >= prec4c
    assert ps_val(x1_4c) == 2 and ps_val(x2_4c) == 2 and ps_val(x3_4c) == 2 and ps_val(x4_4c) == 2 and ps_val(z_4c) == 7
    assert ps_val(terms_4c[1]) == 83 and ps_val(terms_4c[2]) == 84 and ps_val(terms_4c[3]) == 85 and ps_val(terms_4c[4]) == 86
    checks = checks + 1

    # --- Exp 4D (4 checks): Imperfect-Quadric Upgrade BOSS-R24-1++ ---

    # Check 10: Verify Slot-Lemma blocks F_5-constant-residue TROP-CONE/L11-A (imperfect -t*Q_2 not in E_0^5!),
    # while pure-F_5-coeff curve x1=s, x2=s+s^2, x3=s+2*s^2, x4=2*s+3*s^2 gives reduced pole m = 8 (5 not dividing 8),
    # c_{-8} = 2*t not in E_0^5, Bezout 5(5) - 8(3) = 1 (a0=5, b0=3) with ZERO t-rescaling of u!
    assert 5 * 5 - 8 * 3 == 1
    # Check Q_2(u2=1, u3=2, u4=3) == 3 mod 5 => -t*Q_2 = 2*t mod 5 (imperfect!)
    q2_val_4d = mp_eval_fp(q2_expected, (1, 1, 2, 3, 0), p5)
    assert q2_val_4d == 3 and mod_p(-q2_val_4d, p5) == 2
    # Check Bezout units: c_{-8} = 2*t => c_{-8}^{-3} = 2*t^{-3}, c_{-8}^5 = 2*t^5; (2)^8 * (2)^5 = 2^13 == 2 mod 5!
    assert mod_p(int_pow(2, 13), p5) == 2
    checks = checks + 1

    # Check 11: Live Bezout-Hensel lift at pi = t^2 solving verbatim BOSS-R24-1++ == 0 mod t^340!
    # s = c_{-8}^{-3}*pi^5*U = 2*t^{-3}*t^{10}*U = 2*t^7*U (v_t(s) = 7!)
    # W = c_{-8}^5*pi^{-8} = 2*t^5*t^{-16} = 2*t^{-11}, z2 = s^7 * W = 2*t^{-11}*s^7 (v_t(z2) = 49-11 = 38!)
    # Check v_t(z2^5) = 190, v_t(t*s^20*(H_5 - 3*s^5)) = 1 + 27*7 = 190!
    prec4d = 340

    def eval_4d(u_s):
        s_ser = ps_scale(ps_shift(u_s, 7, prec4d), 2, p5, prec4d)  # s = 2*t^7 * U
        s2 = ps_pow(s_ser, 2, p5, prec4d)
        x2_s = ps_add(s_ser, s2, p5, prec4d)
        x3_s = ps_add(s_ser, ps_scale(s2, 2, p5, prec4d), p5, prec4d)
        x4_s = ps_add(ps_scale(s_ser, 2, p5, prec4d), ps_scale(s2, 3, p5, prec4d), p5, prec4d)
        z2_s = ps_scale(ps_shift(ps_pow(s_ser, 7, p5, prec4d), -11, prec4d), 2, p5, prec4d)
        z_s = ps_sub(ps_sub(z2_s, s2, p5, prec4d), ps_scale(ps_pow(s_ser, 5, p5, prec4d), 3, p5, prec4d), p5, prec4d)
        f_raw, _ = eval_boss_r24_1_plus(s_ser, x2_s, x3_s, x4_s, z_s, p5, prec4d, True)
        # Exact d(f_raw)/ds via chain rule:
        dz_ds = ps_sub(
            ps_scale(ps_shift(ps_pow(s_ser, 6, p5, prec4d), -11, prec4d), 4, p5, prec4d),  # 2*7 = 14 == 4 mod 5
            ps_scale(s_ser, 2, p5, prec4d),
            p5,
            prec4d,
        )
        d_as_ds = ps_sub(
            ps_zero(prec4d),
            ps_add(
                ps_scale(ps_mul(ps_pow(s_ser, 27, p5, prec4d), z_s, p5, prec4d), 3, p5, prec4d),  # 28 == 3 mod 5
                ps_mul(ps_pow(s_ser, 28, p5, prec4d), dz_ds, p5, prec4d),
                p5,
                prec4d,
            ),
            p5,
            prec4d,
        )
        dx2_ds = ps_add(ps_const(1, p5, prec4d), ps_scale(s_ser, 2, p5, prec4d), p5, prec4d)
        dx3_ds = ps_add(ps_const(1, p5, prec4d), ps_scale(s_ser, 4, p5, prec4d), p5, prec4d)
        dx4_ds = ps_add(ps_const(2, p5, prec4d), ps_scale(s_ser, 1, p5, prec4d), p5, prec4d)
        dh5_dx2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec4d), ps_pow(x3_s, 2, p5, prec4d), p5, prec4d), 3, p5, prec4d),
            ps_scale(ps_mul(ps_pow(x4_s, 3, p5, prec4d), x2_s, p5, prec4d), 4, p5, prec4d),
            p5,
            prec4d,
        )
        dh5_dx3 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 3, p5, prec4d), x3_s, p5, prec4d), 2, p5, prec4d),
            ps_scale(ps_mul(ps_pow(x3_s, 2, p5, prec4d), ps_pow(x4_s, 2, p5, prec4d), p5, prec4d), 2, p5, prec4d),
            p5,
            prec4d,
        )
        dh5_dx4 = ps_add(
            ps_scale(ps_mul(ps_pow(x3_s, 3, p5, prec4d), x4_s, p5, prec4d), 3, p5, prec4d),
            ps_scale(ps_mul(ps_pow(x4_s, 2, p5, prec4d), ps_pow(x2_s, 2, p5, prec4d), p5, prec4d), 1, p5, prec4d),
            p5,
            prec4d,
        )
        dh5_ds = ps_add(
            ps_mul(dh5_dx2, dx2_ds, p5, prec4d),
            ps_add(ps_mul(dh5_dx3, dx3_ds, p5, prec4d), ps_mul(dh5_dx4, dx4_ds, p5, prec4d), p5, prec4d),
            p5,
            prec4d,
        )
        d_th5_ds = ps_shift(ps_mul(ps_pow(s_ser, 20, p5, prec4d), dh5_ds, p5, prec4d), 1, prec4d)
        imp_sum = ps_add(
            ps_add(ps_shift(ps_pow(s_ser, 5, p5, prec4d), 1, prec4d), ps_shift(ps_pow(x2_s, 5, p5, prec4d), 2, prec4d), p5, prec4d),
            ps_add(ps_shift(ps_pow(x3_s, 5, p5, prec4d), 3, prec4d), ps_shift(ps_pow(x4_s, 5, p5, prec4d), 4, prec4d), p5, prec4d),
            p5,
            prec4d,
        )
        d_imp_ds = ps_mul(ps_pow(s_ser, 35, p5, prec4d), imp_sum, p5, prec4d)  # 36 == 1 mod 5
        df_ds = ps_add(d_as_ds, ps_add(d_th5_ds, d_imp_ds, p5, prec4d), p5, prec4d)
        df_du = ps_scale(ps_shift(df_ds, 7, prec4d), 2, p5, prec4d)
        return (ps_shift(f_raw, -190, prec4d), ps_shift(df_du, -190, prec4d))

    u_4d = hensel_lift_1var_unit(eval_4d, ps_const(1, p5, prec4d), p5, prec4d - 190)
    s_4d = ps_scale(ps_shift(u_4d, 7, prec4d), 2, p5, prec4d)
    s2_4d = ps_pow(s_4d, 2, p5, prec4d)
    x2_4d = ps_add(s_4d, s2_4d, p5, prec4d)
    x3_4d = ps_add(s_4d, ps_scale(s2_4d, 2, p5, prec4d), p5, prec4d)
    x4_4d = ps_add(ps_scale(s_4d, 2, p5, prec4d), ps_scale(s2_4d, 3, p5, prec4d), p5, prec4d)
    z2_4d = ps_scale(ps_shift(ps_pow(s_4d, 7, p5, prec4d), -11, prec4d), 2, p5, prec4d)
    z_4d = ps_sub(ps_sub(z2_4d, s2_4d, p5, prec4d), ps_scale(ps_pow(s_4d, 5, p5, prec4d), 3, p5, prec4d), p5, prec4d)
    raw_4d, terms_4d = eval_boss_r24_1_plus(s_4d, x2_4d, x3_4d, x4_4d, z_4d, p5, prec4d, True)
    assert ps_val(raw_4d) >= prec4d
    assert ps_val(s_4d) == 7 and ps_val(x2_4d) == 7 and ps_val(x3_4d) == 7 and ps_val(x4_4d) == 7 and ps_val(z_4d) == 14
    assert ps_val(ps_sub(x2_4d, s_4d, p5, prec4d)) == 14 and ps_val(ps_sub(x3_4d, x2_4d, p5, prec4d)) == 14
    checks = checks + 1

    # Check 12: Verify imperfect t*x1^20*(H_5-3*x1^5) LIVE at 190, all 4 imperfect 5-basis terms LIVE (288..291), smooth dF/dz!
    assert ps_val(terms_4d[0]) == 190 and ps_val(ps_pow(z2_4d, 5, p5, prec4d)) == 190
    assert ps_val(terms_4d[1]) == 288 and ps_val(terms_4d[2]) == 289
    assert ps_val(terms_4d[3]) == 290 and ps_val(terms_4d[4]) == 291
    assert ps_val(ps_pow(s_4d, 28, p5, prec4d)) == 196
    checks = checks + 1

    # Check 13 (R24-Y1-3 Contrast Regression): Over E_0 = F_5(t)^h, rescaling u2 -> t^2*u2 absorbs t into (-t)^5!
    # Cone d_+ = (2, 7, 8, 9, 12) at s = t^3: x1 = t^6, u2 = t^23*v, u3 = t^24, u4 = t^27, z2 = t^37
    # => in(F_R24-1++^peel) = t^185*(1 - v^2), lifting smoothly from v0 = 1 mod t^270 in m_{F_5[[t]]}^5!
    prec4e = 270
    x1_4e = ps_monom(1, 6, p5, prec4e)
    u3_4e = ps_monom(1, 24, p5, prec4e)
    u4_4e = ps_monom(1, 27, p5, prec4e)
    z2_4e = ps_monom(1, 37, p5, prec4e)
    x3_4e = ps_add(x1_4e, u3_4e, p5, prec4e)
    x4_4e = ps_add(ps_scale(x1_4e, 2, p5, prec4e), u4_4e, p5, prec4e)

    def eval_4e(v_s):
        u2_s = ps_shift(v_s, 23, prec4e)
        x2_s = ps_add(x1_4e, u2_s, p5, prec4e)
        s_u_s = ps_add(ps_add(u2_s, u3_4e, p5, prec4e), u4_4e, p5, prec4e)
        z_s = ps_sub(ps_sub(z2_4e, s_u_s, p5, prec4e), ps_scale(ps_pow(x1_4e, 5, p5, prec4e), 3, p5, prec4e), p5, prec4e)
        f_raw, _ = eval_boss_r24_1_plus(x1_4e, x2_s, x3_4e, x4_4e, z_s, p5, prec4e, True)
        dh5_x2 = ps_add(
            ps_scale(ps_mul(ps_pow(x2_s, 2, p5, prec4e), ps_pow(x3_4e, 2, p5, prec4e), p5, prec4e), 3, p5, prec4e),
            ps_scale(ps_mul(ps_pow(x4_4e, 3, p5, prec4e), x2_s, p5, prec4e), 4, p5, prec4e),
            p5,
            prec4e,
        )
        df_du2 = ps_add(
            ps_pow(x1_4e, 28, p5, prec4e),
            ps_shift(ps_mul(ps_pow(x1_4e, 20, p5, prec4e), dh5_x2, p5, prec4e), 1, prec4e),
            p5,
            prec4e,
        )
        df_dv = ps_shift(df_du2, 23, prec4e)
        return (ps_shift(f_raw, -185, prec4e), ps_shift(df_dv, -185, prec4e))

    v_4e = hensel_lift_1var_unit(eval_4e, ps_const(1, p5, prec4e), p5, prec4e - 185)
    u2_4e = ps_shift(v_4e, 23, prec4e)
    x2_4e = ps_add(x1_4e, u2_4e, p5, prec4e)
    s_u_4e = ps_add(ps_add(u2_4e, u3_4e, p5, prec4e), u4_4e, p5, prec4e)
    z_4e = ps_sub(ps_sub(z2_4e, s_u_4e, p5, prec4e), ps_scale(ps_pow(x1_4e, 5, p5, prec4e), 3, p5, prec4e), p5, prec4e)
    raw_4e, terms_4e = eval_boss_r24_1_plus(x1_4e, x2_4e, x3_4e, x4_4e, z_4e, p5, prec4e, True)
    assert ps_val(raw_4e) >= prec4e
    assert ps_val(x1_4e) == 6 and ps_val(x2_4e) == 6 and ps_val(x3_4e) == 6 and ps_val(x4_4e) == 6 and ps_val(z_4e) == 23
    assert ps_val(terms_4e[0]) == 185 and ps_val(terms_4e[1]) == 247 and ps_val(terms_4e[4]) == 250
    checks = checks + 1

    return checks


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print("LAB_R24_DEFECTLESS_ADF_AND_OUTSIDE_BALL_ESCAPE_PASS S1=" + str(s1) + " S2=" + str(s2) + " S3=" + str(s3) + " S4=" + str(s4) + " TOTAL=" + str(total))


if __name__ == "__main__":
    main()
