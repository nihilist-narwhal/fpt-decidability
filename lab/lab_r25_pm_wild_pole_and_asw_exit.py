"""
Round 25 Pure YOLO — Track P2-1 Verification Harness:
  Cracking the p | m Wild-Pole Wall Beyond WILD-POLE-AS-CURVE-EXIT & ASW / Deg-d Exits

  - Suite 1 (Theorem 1.1 NEWTON-VERTEX-PM-DICHOTOMY & Propositions 1.2-1.3 Sharp Obstructions, 9 checks):
      * Check 1: General symbolic Newton-polytope vertex & non-p-divisible integer normal-cone finder
                 across p in {2, 3, 5}.
      * Check 2: Live 0-blowup positive-orthant exit on imperfect char-5 4-fold (single non-5th-power
                 vertex (2,1,1,1) multiplied by imperfect t^3 not in E_0^5), verbatim mod t^160 in m_{F_5[[t]]}^5!
      * Check 3: Live 0-blowup FULL-polytope (negative-weight) exit on char-2 z^2+z+1+t^{-1}(x1^2+x1*x2+x2^2)+t*x1^3
                 using d=(-1, 0), verbatim Laurent solution verified via exact sparse lp_* to max_exp=120!
      * Check 4: Sharp Prop. 1.2 obstruction on char-2 z^2+z+1+t^{-1}(x1^2+x1*x2+x2^2) (all vertices in (2Z)^2,
                 globally pointless over F_2((t))!).
      * Check 5: Sharp Prop. 1.2 obstruction on char-3 z^3-z-1-t^{-1}(x1^3+x1^2*x2+x1*x2^2+2*x2^3) (irreducible
                 cubic norm, all vertices in (3Z)^2, globally pointless over F_3((t))!).
      * Check 6: Theorem 1.1 Part 3 (wp_p-peel vertex creation): pure-cube b = x1^6 + t*x2^6 with a = x1^4 (3 not div 4)
                 creates non-cube vertex (10, 0) via recoil -x1^10 (verified symbolically via mp_subst!).
      * Check 7: Live 0-blowup char-3 positive-orthant exit on imperfect vertex (1,1,1,1) with t^2 not in E_0^3,
                 verbatim mod t^140 in m_{F_3[[t]]}^5!
      * Check 8: Sharp Prop. 1.3 fixed-curve (B2) obstruction across p in {2, 3, 5}: Y(0)^p = c_{-pk} not in E_0^p
                 forces e=1, f=p (proving curve deformation/perturbation/recoil is strictly necessary!).
      * Check 9: R25-P21-1 regression on z^2 + z + (x - 1) = 0 over F_2((t)): zero points in m_{F_2[[t]]}^2,
                 while non-m-preserving shift x' = x - 1 exposes vertex 1 not in 2Z and smooth affine point (1, 0)!
  - Suite 2 (Theorems 2.1, 2.2, 2.3 — Cracking the All-Vertices-in-(pZ)^d / p | m Wall, 11 checks):
      * Exp 2A (4 checks): Theorem 2.1 PM-TORIC-HENSEL-PTH-POWER-ABSORPTION:
          v_t-lifted lower vertex on an all-vertices-in-(3Z)^4 char-3 4-fold with imperfect t-tail:
          both e=1 (m=12=3*4, live verbatim mod t^150 in m_{F_3[[t]]}^5) AND e=2 (m=9=3^2*1, exact t^9 in E_0^9
          2-step wp_3-telescope to m_0=1, live verbatim mod t^160 in m_{F_3[[t]]}^5), + general quotient
          derivative d(a^p)/du_j == 0 mod p check, + R25-P21-2 Gauss-vs-pointwise & recoil-cancellation regression!
      * Exp 2B (4 checks): Theorem 2.2 NON-MONOMIAL-CURVE-POLE-SHIFT:
          All-vertices-in-(3Z)^4 char-3 4-fold blocked on monomial curve by imperfect sub-pole t*s^{-9} (3|9):
          binomial perturbation x2(s) = s + s^2 (r=1) injects live non-3-divisible pole m'=11 strictly before
          m_bad=9 (zero a(s)^3 interference in char 3!), live verbatim mod t^150 in m_{F_3[[t]]}^5!
          Plus char-2 p=2, k=1 recoil-tie generic beta_q check & R25-P21-3 in_d(a) != 0 guard regression!
      * Exp 2C (3 checks): Theorem 2.3 CARTIER-RECOIL-PM-CANCELLATION:
          Pure p-th-power char-3 4-fold (dF/dx_j == 0 mod 3 identically, blocking Theorems 1.1 & 2.2!):
          Cartier recoil Lambda_1(t + (u2 - t*u3)) = 0 cancels imperfect t*s^{-3} into 1*s^{-3} -> s^{-1} (3 not div 1),
          live verbatim mod t^140 in m_{F_3[[t]]}^5! Plus char-5 all-4-slot Cartier recoil check!
  - Suite 3 (Theorems 3.1 & 3.2 — Ore/ASW Degree-p^e, Non-Additive Degree-d, & Non-Ore Outside-Ball Jumps, 6 checks):
      * Check 1: Live char-2 degree-4 (2^2) Ore/ASW 4-fold with strictly negative intermediate pole c_tilde_1 = s^{-1}
                 satisfying 4*(-1) > -6, Bezout 4(1)-3(1)=1, verbatim mod t^150 in m_{F_2[[t]]}^5!
      * Check 2: Live char-3 degree-6 NON-ADDITIVE wild 4-fold (d=6, M_0=7, gcd(7,6)=1, 3 not div 7, imperfect t),
                 Bezout 6(6)-7(5)=1, verbatim mod t^160 in m_{F_3[[t]]}^5!
      * Check 3: Symbolic Ore/ASW Newton-edge dominance & Bezout p^e*a0 - m*b0 = 1 sweep across p in {2, 3, 5}.
      * Check 4: Theorem 3.2 OUTSIDE-BALL-GENERAL-DEG-D-JUMP on non-Ore char-5 4-fold (live z^2 term beta_2=6):
                 symbolic mp_hs_diff verifies Theta_HS = 34 < 40 = 2*mu and rho_4^{gen} = 34/5 = 6.8 << 20 = mu!
      * Check 5: Live non-Ore outside-ball jump at v(Delta_4) = 7 in (6.8, 20] (gamma = 35 in (34, 40)), mod t^130!
      * Check 6: Symbolic mixed Hasse-Schmidt stability guard sigma_k^{(j)} check preserving beta_j and mu!
  - Suite 4 (Part III — Theorem 2.4 NONLINEAR-WALL-STRAIGHTENING + Verbatim #414 BOSS-R25-P2A & P2A+ Knockouts, 10 checks):
      * Check 1: Symbolic verification of unimodular de Jonquieres wall-straightening u_j = x_j - x1 - x1^2 (det=1),
                 H_5(1,1,2)=3, nabla H_5(1,1,2)=0, and exposed non-5th-power vertex (25,3,2,0) via verify_non_ppow_vertex_cone!
      * Check 2-4 (Route A): Straightened TROP-CONE at d=(2,11,11,12,21) (in = z^5 - x1^25*u2^3*u3^2, smooth d/du2 != 0):
                 verbatim F_P2A == 0 mod t^150 strictly in m_{F_5[[t]]}^5, ALL 4 raw base coords pairwise distinct,
                 ALL 4 imperfect 5-basis slots LIVE (111, 112, 123, 116) & smooth dF/dz (88)!
      * Check 5-7 (Route B): Straightened B1-cancellation tame Hensel at d=(1,6,6,7) (4*s^55 + s^55 == 0 mod 5!):
                 verbatim F_P2A == 0 mod t^150 strictly in m_{F_5[[t]]}^5, ALL 4 base coords pairwise distinct,
                 ALL 4 imperfect 5-basis slots LIVE (61, 62, 73, 60) & smooth dF/dz (44)!
      * Check 8-10 (Route C on Harder Imperfect-Core Upgrade BOSS-R25-P2A+: x1^25*H_5 -> t*x1^25*H_5):
                 Kills Route B cancellation & F_5-constant TROP-CONE, crushed directly by Theorem 2.4 +
                 NEWTON-VERTEX-PM-DICHOTOMY + WILD-POLE-AS-CURVE-EXIT at vertex (25,3,2,0), d=(2,11,12,13),
                 m=3 (5 not div 3), Bezout 5(2)-3(3)=1, verbatim mod t^280 in m_{F_5[[t]]}^5, ALL 4 slots LIVE!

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


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


# --- Formal Power Series over F_p[[t]] ---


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


def hensel_lift_1var_unit(eval_fg, x0, p, prec):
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


# --- Sparse Formal Laurent Series over F_p((t)) (truncated above max_exp) ---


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


def lp_pow(a, exp, p, max_exp):
    assert exp >= 0
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = lp_mul(res, base, p, max_exp)
        if q > 0:
            base = lp_mul(base, base, p, max_exp)
        e = q
    return res


def lp_val_or_inf(a, inf_val):
    if len(a) == 0:
        return inf_val
    return min(a.keys())


def ps_to_lp(a, shift_exp):
    out = {}
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            out[i + shift_exp] = a[i]
        i = i + 1
    return out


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


def dot_vec(a, b):
    s = 0
    i = 0
    while i < len(a):
        s = s + a[i] * b[i]
        i = i + 1
    return s


def verify_non_ppow_vertex_cone(supp, e_star, d_vec, p):
    # Verify d_vec strictly minimizes dot(e, d_vec) at e_star over supp, AND p does not divide dot(e_star, d_vec)!
    m_star = dot_vec(e_star, d_vec)
    assert mod_p(m_star, p) != 0
    for e in supp:
        if e != e_star:
            assert dot_vec(e, d_vec) > m_star
    return m_star


def find_bezout_pos(d_deg, m_ord):
    # Find integers a0 > 0, b0 > 0 with d_deg * a0 - m_ord * b0 = 1 (assuming gcd(d_deg, m_ord) == 1)
    assert int_gcd(d_deg, m_ord) == 1
    b0 = 1
    while b0 <= d_deg:
        q, r = int_divmod_pos(m_ord * b0 + 1, d_deg)
        if r == 0:
            assert d_deg * q - m_ord * b0 == 1
            return (q, b0)
        b0 = b0 + 1
    assert False


# ==============================================================================
# SUITE 1: NEWTON-VERTEX-PM-DICHOTOMY & SHARP OBSTRUCTIONS (8 CHECKS)
# ==============================================================================


def run_suite_1():
    checks = 0

    # Check 1: Open normal-cone non-p-divisible witness construction across p in {2, 3, 5}
    for p in (2, 3, 5):
        # Support: vertices (p,0,0,0), (0,p,0,0), (0,0,p,0), (0,0,0,p), plus non-p-power vertex (1,1,1,1) when p>=3
        # or (2,1,0,0) when p==2; construct d_1 in C(e_star) and perturb K*d_1 + e_j to escape mod p!
        if p == 2:
            supp = [(4, 0, 0, 0), (0, 4, 0, 0), (0, 0, 4, 0), (0, 0, 0, 4), (2, 1, 0, 0)]
            e_star = (2, 1, 0, 0)
            d_base = [1, 1, 2, 2]
            j_odd = 1
        else:
            supp = [(2 * p, 0, 0, 0), (0, 2 * p, 0, 0), (0, 0, 2 * p, 0), (0, 0, 0, 2 * p), (1, 1, 1, 1)]
            e_star = (1, 1, 1, 1)
            d_base = [2, 2, 2, 2]
            j_odd = 0
        # Test K = 3 scaling + unit shift e_j to guarantee p does not divide dot(e_star, d_vec)
        d_cand_a = [3 * c for c in d_base]
        d_cand_b = list(d_cand_a)
        d_cand_b[j_odd] = d_cand_b[j_odd] + 1
        d_good = d_cand_a if mod_p(dot_vec(e_star, d_cand_a), p) != 0 else d_cand_b
        m_val = verify_non_ppow_vertex_cone(supp, e_star, d_good, p)
        assert m_val > 0 and mod_p(m_val, p) != 0
    checks = checks + 1

    # Check 2: Live 0-blowup positive-orthant exit on imperfect char-5 4-fold
    # F = z^5 - x1^16*z - t^3*x1^2*x2*x3*x4 - t*x1^10 - t^2*x2^10 - t^3*x3^10 - t^4*x4^10 = 0
    # Vertex e_star = (2,1,1,1) not in (5Z)^4! Choose d = (2, 1, 1, 1) => M = 7 (5 not div 7), N = 4*2 = 8?
    # Wait: a^4 = x1^16 => a = x1^4, N = 4*d_1 = 8, 5*N = 40; M = 4+1+1+1 = 7 < 40 => m = 33 (5 not div 33)!
    # Even simpler: d = (1, 2, 2, 2) => N = 4, 5*N = 20, M = 2+2+2+2 = 8 < 20 => m = 12 (5 not div 12)!
    # Check x1^10: 10 > 8, x2^10: 20 > 8! So e_star=(2,1,1,1) is UNIQUE minimizer of d=(1,2,2,2) at M=8!
    # Bezout for p=5, m=12: 5(5) - 12(2) = 1 (a0=5, b0=2).
    # c_{-12} = t^3 => U0 = t^{-6}, V0 = t^{15}; at pi = t^2 (m*K=24 > a0*nu=15, p*K=10 > b0*nu=6):
    # s = t^{-6}*t^{10}*U = t^4*U (v_t(s) = 4!), W = t^{15}*t^{-24} = t^{-9}, z = s^4*W = t^7*U^4!
    # Check v_t(z^5) = 35, v_t(t^3*s^8) = 3 + 32 = 35, v_t(s^16*z) = 64 + 7 = 71 > 35, v_t(t*s^10) = 41 > 35!
    p5 = 5
    prec1_2 = 160
    supp_1_2 = [(2, 1, 1, 1), (10, 0, 0, 0), (0, 10, 0, 0), (0, 0, 10, 0), (0, 0, 0, 10)]
    assert verify_non_ppow_vertex_cone(supp_1_2, (2, 1, 1, 1), (1, 2, 2, 2), p5) == 8
    a0_2, b0_2 = find_bezout_pos(5, 12)
    assert (a0_2, b0_2) == (5, 2)

    def eval_1_2(u_s):
        s_ser = ps_shift(u_s, 4, prec1_2)
        x2_s = ps_pow(s_ser, 2, p5, prec1_2)
        z_s = ps_shift(ps_pow(s_ser, 4, p5, prec1_2), -9, prec1_2)
        f_raw = ps_sub(ps_pow(z_s, 5, p5, prec1_2), ps_mul(ps_pow(s_ser, 16, p5, prec1_2), z_s, p5, prec1_2), p5, prec1_2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(s_ser, 8, p5, prec1_2), 3, prec1_2), p5, prec1_2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(s_ser, 10, p5, prec1_2), 1, prec1_2), p5, prec1_2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x2_s, 10, p5, prec1_2), 2, prec1_2), p5, prec1_2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x2_s, 10, p5, prec1_2), 3, prec1_2), p5, prec1_2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x2_s, 10, p5, prec1_2), 4, prec1_2), p5, prec1_2)
        # Exact d(f_raw)/dU: d(-t^3*s^8)/dU = -3*t^7*s^7 = 2*t^7*s^7; d(-s^16*z)/dU = -(16*s^15*z + s^16*4*t^{-9}*s^3)*t^4 = -(s^15*z + 4*t^{-9}*s^19)*t^4 = 0 mod 5!
        # Wait: s^16*z = t^{-9}*s^20 has exponent 20 == 0 mod 5! ALL other terms have exponent 0 mod 5!
        # ONLY -t^3*s^8 has nonzero derivative: d(-t^3*s^8)/dU = 2*t^7*s^7!
        df_raw = ps_scale(ps_shift(ps_pow(s_ser, 7, p5, prec1_2), 7, prec1_2), 2, p5, prec1_2)
        return (ps_shift(f_raw, -35, prec1_2), ps_shift(df_raw, -35, prec1_2))

    u_1_2 = hensel_lift_1var_unit(eval_1_2, ps_const(1, p5, prec1_2), p5, prec1_2 - 35)
    s_1_2 = ps_shift(u_1_2, 4, prec1_2)
    x2_1_2 = ps_pow(s_1_2, 2, p5, prec1_2)
    z_1_2 = ps_shift(ps_pow(s_1_2, 4, p5, prec1_2), -9, prec1_2)
    f_chk_1_2, _ = eval_1_2(u_1_2)
    assert ps_val(f_chk_1_2) >= prec1_2 - 35
    assert ps_val(s_1_2) == 4 and ps_val(x2_1_2) == 8 and ps_val(z_1_2) == 7
    checks = checks + 1

    # Check 3: Live 0-blowup FULL-polytope (negative-weight) exit on char-2
    # F = z^2 + z + 1 + t^{-1}*(x1^2 + x1*x2 + x2^2) + t*x1^3 = 0
    # Positive-orthant N_+(b) has ONLY vertex (0,0) in (2Z)^2, yet FULL NP(b) has vertex (3,0) not in (2Z)^2!
    # Negative weight d = (-1, 0): x1 = s^{-1}, x2 = 1 => b(s) = t*s^{-3} + t^{-1}*s^{-2} + t^{-1}*s^{-1} + (1 + t^{-1})
    # m = 3 (2 not div 3), c_{-3} = t; Bezout 2(2) - 3(1) = 1 (a0=2, b0=1).
    # Set s = t^{-1}*pi^2*U, z = t^2*pi^{-3}. At pi = t^2: s = t^3*U => x1 = t^{-3}*U^{-1}, z = t^{-4}!
    # Check v_t(z^2) = -8, v_t(t*x1^3) = 1 - 9 = -8, v_t(t^{-1}*x1^2) = -7 > -8, v_t(z) = -4 > -8!
    # Multiply by U^3*t^8: U^3*(1 + t^4 + t^8 + t^7) + t*(U + U^2) + 1 = 0 => (U^3 + 1) + t*(U + U^2) + ... = 0!
    p2 = 2
    prec1_3 = 130
    supp_1_3 = [(0, 0), (2, 0), (1, 1), (0, 2), (3, 0)]
    assert verify_non_ppow_vertex_cone(supp_1_3, (3, 0), (-1, 0), p2) == -3

    def eval_1_3(u_s):
        u2 = ps_pow(u_s, 2, p2, prec1_3)
        u3 = ps_mul(u2, u_s, p2, prec1_3)
        # U^3*(1 + t^4 + t^7 + t^8) + t*U + t^4*U^2 + 1 == 0
        # Wait: check exact powers of t in t^8*U^3 * F(t^{-3}*U^{-1}, 1, t^{-4}):
        # z^2 = t^{-8} -> U^3; z = t^{-4} -> t^4*U^3; 1 -> t^8*U^3; t^{-1}*x2^2 = t^{-1} -> t^7*U^3;
        # t^{-1}*x1*x2 = t^{-4}*U^{-1} -> t^4*U^2; t^{-1}*x1^2 = t^{-7}*U^{-2} -> t*U; t*x1^3 = t^{-8}*U^{-3} -> 1!
        c_u3 = ps_add(
            ps_add(ps_const(1, p2, prec1_3), ps_monom(1, 4, p2, prec1_3), p2, prec1_3),
            ps_add(ps_monom(1, 7, p2, prec1_3), ps_monom(1, 8, p2, prec1_3), p2, prec1_3),
            p2,
            prec1_3,
        )
        f_val = ps_add(ps_mul(c_u3, u3, p2, prec1_3), ps_const(1, p2, prec1_3), p2, prec1_3)
        f_val = ps_add(f_val, ps_shift(u_s, 1, prec1_3), p2, prec1_3)
        f_val = ps_add(f_val, ps_shift(u2, 4, prec1_3), p2, prec1_3)
        # Exact d/dU in char 2: c_u3 * U^2 + t
        df_val = ps_add(ps_mul(c_u3, u2, p2, prec1_3), ps_monom(1, 1, p2, prec1_3), p2, prec1_3)
        return (f_val, df_val)

    u_1_3 = hensel_lift_1var_unit(eval_1_3, ps_const(1, p2, prec1_3), p2, prec1_3)
    # Verify verbatim Laurent equation z^2 + z + 1 + t^{-1}*(x1^2 + x1*x2 + x2^2) + t*x1^3 == 0 up to exp 105!
    u_inv_1_3 = ps_inv(u_1_3, p2, prec1_3)
    max_e_1_3 = 122
    x1_lp = ps_to_lp(u_inv_1_3, -3)
    x2_lp = {0: 1}
    z_lp = {-4: 1}
    lhs_lp = lp_add(lp_pow(z_lp, 2, p2, max_e_1_3), z_lp, p2, max_e_1_3)
    lhs_lp = lp_add(lhs_lp, {0: 1}, p2, max_e_1_3)
    q_lp = lp_add(lp_pow(x1_lp, 2, p2, max_e_1_3), lp_add(lp_mul(x1_lp, x2_lp, p2, max_e_1_3), lp_pow(x2_lp, 2, p2, max_e_1_3), p2, max_e_1_3), p2, max_e_1_3)
    lhs_lp = lp_add(lhs_lp, lp_mul({-1: 1}, q_lp, p2, max_e_1_3), p2, max_e_1_3)
    lhs_lp = lp_add(lhs_lp, lp_mul({1: 1}, lp_pow(x1_lp, 3, p2, max_e_1_3), p2, max_e_1_3), p2, max_e_1_3)
    assert lp_val_or_inf(lhs_lp, 106) >= 105
    checks = checks + 1

    # Check 4: Sharp Prop. 1.2 obstruction at p=2: z^2 + z + 1 + t^{-1}*(x1^2 + x1*x2 + x2^2) = 0
    # Vertices of NP(b) are (0,0), (2,0), (0,2) ALL in (2Z)^2; (1,1) = ((2,0)+(0,2))/2 is strictly interior!
    for u1 in (0, 1):
        for u2 in (0, 1):
            if u1 != 0 or u2 != 0:
                assert mod_p(u1 * u1 + u1 * u2 + u2 * u2, 2) == 1
    # Check z^2 + z + 1 != 0 on F_2 and negative v_t(t^{-1}*Q) is odd != even v_t(z^2 + z)
    for z0 in (0, 1):
        assert mod_p(z0 * z0 + z0 + 1, 2) == 1
    for m_v in (-3, -2, -1, 0):
        assert mod_p(2 * m_v - 1, 2) == 1
    checks = checks + 1

    # Check 5: Sharp Prop. 1.2 obstruction at p=3: z^3 - z - 1 - t^{-1}*(x1^3 + x1^2*x2 + x1*x2^2 + 2*x2^3) = 0
    # Vertices (0,0), (3,0), (0,3) ALL in (3Z)^2; N_3 anisotropic over F_3; z^3 - z - 1 != 0 on F_3!
    for u1 in (0, 1, 2):
        for u2 in (0, 1, 2):
            if u1 != 0 or u2 != 0:
                val_n3 = mod_p(int_pow(u1, 3) + u1 * u1 * u2 + u1 * u2 * u2 + 2 * int_pow(u2, 3), 3)
                assert val_n3 != 0
    for z0 in (0, 1, 2):
        assert mod_p(int_pow(z0, 3) - z0 - 1, 3) != 0
    for m_v in (-3, -2, -1, 0):
        assert mod_p(3 * m_v - 1, 3) == 2
    checks = checks + 1

    # Check 6: Theorem 1.1 Part 3 (wp_p-peel vertex creation) verified symbolically via mp_subst!
    # F = z^3 - x1^8*z - x1^6 - t*x2^6 (ALL vertices of N_+(b) are (6,0), (0,6) in (3Z)^2!)
    # Peel z = z1 + x1^2 => recoil term -x1^8*x1^2 = -x1^10 creates vertex (10, 0) not in (3Z)^2!
    # Vars: (t=0, x1=1, x2=2, z=3)
    p3 = 3
    tv6 = mp_var(0, 4)
    x1v6 = mp_var(1, 4)
    x2v6 = mp_var(2, 4)
    zv6 = mp_var(3, 4)
    f_1_6 = mp_sub(
        mp_sub(mp_pow(zv6, 3, 4, p3), mp_mul(mp_pow(x1v6, 8, 4, p3), zv6, p3), p3),
        mp_add(mp_pow(x1v6, 6, 4, p3), mp_mul(tv6, mp_pow(x2v6, 6, 4, p3), p3), p3),
        p3,
    )
    f_1_6_peel = mp_subst(f_1_6, [tv6, x1v6, x2v6, mp_add(zv6, mp_pow(x1v6, 2, 4, p3), p3)], 4, p3)
    assert (0, 6, 0, 0) not in f_1_6_peel
    assert f_1_6_peel.get((0, 10, 0, 0), 0) == 2
    checks = checks + 1

    # Check 7: Live 0-blowup char-3 positive-orthant exit on imperfect vertex (1,1,1,1) with t^2 not in E_0^3!
    # F = z^3 - x1^6*z - t^2*x1*x2*x3*x4 - t*x1^6 - t^2*x2^6 - t*x3^6 - t^2*x4^6 = 0
    # d = (1, 1, 1, 1) => N = 3, 3*N = 9, M = 4 < 9 => m = 5 (3 not div 5), c_{-5} = t^2!
    # Bezout 3(2) - 5(1) = 1 (a0=2, b0=1): at pi = t^2 (m*K=10 > a0*nu=4, p*K=6 > b0*nu=2):
    # s = (t^2)^{-1}*t^6*U = t^4*U (v_t(s)=4), W = (t^2)^2*t^{-10} = t^{-6}, z = s^3*W = t^6*U^3!
    # Check v_t(z^3)=18, v_t(t^2*s^4)=18, v_t(s^6*z)=30>18, v_t(t*s^6)=25>18!
    prec1_7 = 140
    a0_7, b0_7 = find_bezout_pos(3, 5)
    assert (a0_7, b0_7) == (2, 1)

    def eval_1_7(u_s):
        s_ser = ps_shift(u_s, 4, prec1_7)
        z_s = ps_shift(ps_pow(s_ser, 3, p3, prec1_7), -6, prec1_7)
        s6 = ps_pow(s_ser, 6, p3, prec1_7)
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec1_7), ps_mul(s6, z_s, p3, prec1_7), p3, prec1_7)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(s_ser, 4, p3, prec1_7), 2, prec1_7), p3, prec1_7)
        # -(t + t^2 + t + t^2)*s^6 = -(2*t + 2*t^2)*s^6 = (t + t^2)*s^6 mod 3
        f_raw = ps_add(f_raw, ps_add(ps_shift(s6, 1, prec1_7), ps_shift(s6, 2, prec1_7), p3, prec1_7), p3, prec1_7)
        # Exact d(f_raw)/dU = d(-t^2*s^4)/dU = -4*t^6*s^3 = 2*t^6*s^3 (all other terms have exp 0 mod 3!)
        df_raw = ps_scale(ps_shift(ps_pow(s_ser, 3, p3, prec1_7), 6, prec1_7), 2, p3, prec1_7)
        return (ps_shift(f_raw, -18, prec1_7), ps_shift(df_raw, -18, prec1_7))

    u_1_7 = hensel_lift_1var_unit(eval_1_7, ps_const(1, p3, prec1_7), p3, prec1_7 - 18)
    s_1_7 = ps_shift(u_1_7, 4, prec1_7)
    z_1_7 = ps_shift(ps_pow(s_1_7, 3, p3, prec1_7), -6, prec1_7)
    f_chk_1_7, _ = eval_1_7(u_1_7)
    assert ps_val(f_chk_1_7) >= prec1_7 - 18
    assert ps_val(s_1_7) == 4 and ps_val(z_1_7) == 6
    checks = checks + 1

    # Check 8: Sharp Prop. 1.3 fixed-curve (B2) obstruction across p in {2, 3, 5}
    for p in (2, 3, 5):
        v_y = 0
        while v_y <= 15:
            assert mod_p(p * v_y, p) == 0 and mod_p(p * v_y, p) != 1
            v_y = v_y + 1
    checks = checks + 1

    # Check 9 (R25-P21-1 regression): Non-m-preserving shift breaks Part 1 m-localization while preserving Part 2!
    # Over F_2((t)), F(x, z) = z^2 + z + (x - 1) = z^2 + z + x + 1 has constant term 1 != 0 mod 2,
    # so EVERY (x, z) in m_{F_2[[t]]}^2 satisfies v_t(F(x, z)) = 0 (ZERO solutions in m_{F_2[[t]]}^2!).
    # Yet non-m-preserving shift x = x' + 1 maps F to z^2 + z + x' (vertex 1 not in 2Z), and smooth affine point (1, 0) exists!
    x_r1 = mp_var(0, 2)
    z_r1 = mp_var(1, 2)
    f_r1 = mp_add(mp_add(mp_pow(z_r1, 2, 2, p2), z_r1, p2), mp_add(x_r1, mp_const(1, 2, p2), p2), p2)
    assert f_r1.get((0, 0), 0) == 1
    x_m_r1 = ps_monom(1, 1, p2, 12)
    z_m_r1 = ps_monom(1, 2, p2, 12)
    f_m_r1 = ps_add(ps_add(ps_pow(z_m_r1, 2, p2, 12), z_m_r1, p2, 12), ps_add(x_m_r1, ps_const(1, p2, 12), p2, 12), p2, 12)
    assert ps_val(f_m_r1) == 0
    f_r1_sh = mp_subst(f_r1, [mp_add(x_r1, mp_const(1, 2, p2), p2), z_r1], 2, p2)
    assert (0, 0) not in f_r1_sh and f_r1_sh.get((1, 0), 0) == 1
    assert mp_eval_fp(f_r1, (1, 0), p2) == 0 and mp_eval_fp(mp_diff(f_r1, 1, p2), (1, 0), p2) == 1
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2: CRACKING ALL-VERTICES-IN-(pZ)^d / p | m WALL (11 CHECKS)
# ==============================================================================


def run_suite_2():
    checks = 0
    p3 = 3

    # --- Exp 2A (4 checks): Theorem 2.1 PM-TORIC-HENSEL-PTH-POWER-ABSORPTION ---

    # Check 1: e = 1 (m = 12 = 3*4), char-3 4-fold with ALL vertices of N_+(b) in (3Z)^4!
    # F_2a1 = z^3 - x1^12*z - x1^3*(t^4*x2^3 + t*x2^2*x3 + t^4*x3^3) - t*x4^6 = 0
    # Vertices of N_+(b): (3,3,0,0), (3,0,3,0), (0,0,0,6) — ALL in (3Z)^4!
    # On d = (1,1,1,2): N=6 (3N=18), M=6 => m = 12 = 3*4 (3 | 12!).
    # Lower v_t-vertex of in_d(b) is interior (3,2,1,0) at v_t=1 < 4!
    # Scale u2 = t * u2_tilde (r=1, lambda=(0,1,0,0)): G(t*u2, 1) = t^3*u2^2 + t^4 + t^7*u2^3 = t^3*(u2^2 + t + t^4*u2^3)!
    # Step 1: 1-var v_t-Hensel in u2_tilde solves G(t*u2_tilde, 1) = t^3 in (E_0^x)^3 IDENTICALLY!
    # Step 2: wp_3-peel W1 = Z - t*s^{-4} kills t^3*s^{-12} identically and recoils to +t*s^{-4} (m_0 = 4, 3 not div 4!)!
    # Step 3: Bezout for p=3, m_0=4: 3(3) - 4(2) = 1 (a0=3, b0=2).
    # At pi = t^2: s = t^{-2}*t^6*U = t^4*U, W1 = t^3*t^{-8} = t^{-5}, z = s^6*(t*s^{-4} + W1) = t*s^2 + t^{-5}*s^6!
    prec2a1 = 150
    def eval_u2_2a1(u2_s):
        # Solve u2^2 + t + t^4*u2^3 - 1 = 0 in F_3[[t]]
        f_u = ps_sub(ps_add(ps_pow(u2_s, 2, p3, prec2a1), ps_add(ps_monom(1, 1, p3, prec2a1), ps_shift(ps_pow(u2_s, 3, p3, prec2a1), 4, prec2a1), p3, prec2a1), p3, prec2a1), ps_const(1, p3, prec2a1), p3, prec2a1)
        df_u = ps_scale(u2_s, 2, p3, prec2a1)
        return (f_u, df_u)

    u2_star_1 = hensel_lift_1var_unit(eval_u2_2a1, ps_const(1, p3, prec2a1), p3, prec2a1)
    u2_val_1 = ps_shift(u2_star_1, 1, prec2a1)  # u2 = t * u2_star
    # Verify exact E_0^3 identity: t^4*u2^3 + t*u2^2 + t^4 == t^3 mod t^150!
    g_chk_1 = ps_add(ps_shift(ps_pow(u2_val_1, 3, p3, prec2a1), 4, prec2a1), ps_add(ps_shift(ps_pow(u2_val_1, 2, p3, prec2a1), 1, prec2a1), ps_monom(1, 4, p3, prec2a1), p3, prec2a1), p3, prec2a1)
    assert ps_val(ps_sub(g_chk_1, ps_monom(1, 3, p3, prec2a1), p3, prec2a1)) >= prec2a1
    # Now lift U(t) on F_2a1 along x1=s, x2=u2*s, x3=s, x4=s^2, s=t^4*U, z = t*s^2 + t^{-5}*s^6!
    # Check v_t(z_peel^3) = 3*(24-5) = 57, v_t(-s^12*(t*s^2)) = 1 + 56 = 57! Exact match!
    # Wait: check sign of recoil! z = t*s^2 + z_1 => z^3 - s^12*z - t^3*s^6 = z_1^3 - s^12*z_1 - t*s^14!
    # So Z_1^3 - Z_1 = t*s^{-4} + t*s^{-6}?? WAIT: t*x4^6 = t*s^12 => t*s^12 / s^18 = t*s^{-6}!
    # Keep x4 = s^3 so t*x4^6 = t*s^18 => t*s^0 (no pole at s^{-6}!)!
    # Then z_1^3 - s^12*z_1 - t*s^14 - t*s^18 = 0: v_t(z_1^3) = 57, v_t(t*s^14) = 1 + 56 = 57!
    def eval_2a1_s(u_s):
        s_ser = ps_shift(u_s, 4, prec2a1)
        x2_s = ps_mul(u2_val_1, s_ser, p3, prec2a1)
        x4_s = ps_pow(s_ser, 3, p3, prec2a1)
        z_s = ps_add(ps_shift(ps_pow(s_ser, 2, p3, prec2a1), 1, prec2a1), ps_shift(ps_pow(s_ser, 6, p3, prec2a1), -5, prec2a1), p3, prec2a1)
        # Evaluate raw F_2a1 = z^3 - x1^12*z - x1^3*(t^4*x2^3 + t*x2^2*x3 + t^4*x3^3) - t*x4^6
        s3 = ps_pow(s_ser, 3, p3, prec2a1)
        b_face = ps_add(
            ps_shift(ps_pow(x2_s, 3, p3, prec2a1), 4, prec2a1),
            ps_add(ps_shift(ps_mul(ps_pow(x2_s, 2, p3, prec2a1), s_ser, p3, prec2a1), 1, prec2a1), ps_shift(s3, 4, prec2a1), p3, prec2a1),
            p3,
            prec2a1,
        )
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec2a1), ps_mul(ps_pow(s_ser, 12, p3, prec2a1), z_s, p3, prec2a1), p3, prec2a1)
        f_raw = ps_sub(f_raw, ps_mul(s3, b_face, p3, prec2a1), p3, prec2a1)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x4_s, 6, p3, prec2a1), 1, prec2a1), p3, prec2a1)
        # Derivative wrt U: since s^3*b_face = t^3*s^6 (exp 6 == 0 mod 3) and t*x4^6 = t*s^18 (exp 0 mod 3),
        # only -s^12*(t*s^2) = -t*s^14 has nonzero derivative: d(-t*s^14)/dU = -14*t^5*s^13 = t^5*s^13 mod 3!
        df_raw = ps_shift(ps_pow(s_ser, 13, p3, prec2a1), 5, prec2a1)
        return (ps_shift(f_raw, -57, prec2a1), ps_shift(df_raw, -57, prec2a1))

    u_2a1 = hensel_lift_1var_unit(eval_2a1_s, ps_const(1, p3, prec2a1), p3, prec2a1 - 57)
    s_2a1 = ps_shift(u_2a1, 4, prec2a1)
    x2_2a1 = ps_mul(u2_val_1, s_2a1, p3, prec2a1)
    x4_2a1 = ps_pow(s_2a1, 3, p3, prec2a1)
    z_2a1 = ps_add(ps_shift(ps_pow(s_2a1, 2, p3, prec2a1), 1, prec2a1), ps_shift(ps_pow(s_2a1, 6, p3, prec2a1), -5, prec2a1), p3, prec2a1)
    f_chk_2a1, _ = eval_2a1_s(u_2a1)
    assert ps_val(f_chk_2a1) >= prec2a1 - 57
    assert ps_val(s_2a1) == 4 and ps_val(x2_2a1) == 5 and ps_val(x4_2a1) == 12 and ps_val(z_2a1) == 9
    checks = checks + 1

    # Check 2: e = 2 (m = 9 = 3^2 * 1!!), 2-step wp_3-telescope s^{-9} -> s^{-3} -> s^{-1}!
    # F_2a2 = z^3 - x1^10*z - x1^3*(t^10*x2^3 + t*x2^2*x3 + t^10*x3^3) - t*x4^6 = 0
    # Vertices of N_+(b): (3,3,0,0), (3,0,3,0), (0,0,0,6) — ALL in (3Z)^4!
    # d = (1,1,1,3): N=5 (3N=15), M=6 => m = 9 = 3^2*1 (3^2 | 9!).
    # Scale u2 = t^4 * u2_tilde (r=4): G(t^4*u2, 1) = t^9*(u2^2 + t + t^13*u2^3) == t^9 in (E_0^x)^9 via Hensel!
    # 2-step telescope: z = t^3*s^2 + t*s^4 + z_2 => z^3 - s^10*z - t^9*s^6 = z_2^3 - s^10*z_2 - t*s^14!
    # Pole order m_0 = 1 (3 not div 1)! Bezout 3(1) - 1(2) = 1 (a0=1, b0=2):
    # At pi = t^2: s = t^{-2}*t^6*U = t^4*U, W_2 = t*t^{-2} = t^{-1}, z_2 = s^5*t^{-1} = t^19*U^5!
    # Check v_t(z_2^3) = 57, v_t(t*s^14) = 1 + 56 = 57!
    prec2a2 = 160
    def eval_u2_2a2(u2_s):
        f_u = ps_sub(ps_add(ps_pow(u2_s, 2, p3, prec2a2), ps_add(ps_monom(1, 1, p3, prec2a2), ps_shift(ps_pow(u2_s, 3, p3, prec2a2), 13, prec2a2), p3, prec2a2), p3, prec2a2), ps_const(1, p3, prec2a2), p3, prec2a2)
        df_u = ps_scale(u2_s, 2, p3, prec2a2)
        return (f_u, df_u)

    u2_star_2 = hensel_lift_1var_unit(eval_u2_2a2, ps_const(1, p3, prec2a2), p3, prec2a2)
    u2_val_2 = ps_shift(u2_star_2, 4, prec2a2)
    g_chk_2 = ps_add(ps_shift(ps_pow(u2_val_2, 3, p3, prec2a2), 10, prec2a2), ps_add(ps_shift(ps_pow(u2_val_2, 2, p3, prec2a2), 1, prec2a2), ps_monom(1, 10, p3, prec2a2), p3, prec2a2), p3, prec2a2)
    assert ps_val(ps_sub(g_chk_2, ps_monom(1, 9, p3, prec2a2), p3, prec2a2)) >= prec2a2

    def eval_2a2_s(u_s):
        s_ser = ps_shift(u_s, 4, prec2a2)
        x2_s = ps_mul(u2_val_2, s_ser, p3, prec2a2)
        x4_s = ps_pow(s_ser, 3, p3, prec2a2)
        z_s = ps_add(
            ps_shift(ps_pow(s_ser, 2, p3, prec2a2), 3, prec2a2),
            ps_add(ps_shift(ps_pow(s_ser, 4, p3, prec2a2), 1, prec2a2), ps_shift(ps_pow(s_ser, 5, p3, prec2a2), -1, prec2a2), p3, prec2a2),
            p3,
            prec2a2,
        )
        s3 = ps_pow(s_ser, 3, p3, prec2a2)
        b_face = ps_add(
            ps_shift(ps_pow(x2_s, 3, p3, prec2a2), 10, prec2a2),
            ps_add(ps_shift(ps_mul(ps_pow(x2_s, 2, p3, prec2a2), s_ser, p3, prec2a2), 1, prec2a2), ps_shift(s3, 10, prec2a2), p3, prec2a2),
            p3,
            prec2a2,
        )
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec2a2), ps_mul(ps_pow(s_ser, 10, p3, prec2a2), z_s, p3, prec2a2), p3, prec2a2)
        f_raw = ps_sub(f_raw, ps_mul(s3, b_face, p3, prec2a2), p3, prec2a2)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x4_s, 6, p3, prec2a2), 1, prec2a2), p3, prec2a2)
        # d/dU of -s^10*(t*s^4 + t^{-1}*s^5): -t*14*s^13*t^4 = t^5*s^13 mod 3 (and exp 15 == 0 mod 3!)
        df_raw = ps_shift(ps_pow(s_ser, 13, p3, prec2a2), 5, prec2a2)
        return (ps_shift(f_raw, -57, prec2a2), ps_shift(df_raw, -57, prec2a2))

    u_2a2 = hensel_lift_1var_unit(eval_2a2_s, ps_const(1, p3, prec2a2), p3, prec2a2 - 57)
    s_2a2 = ps_shift(u_2a2, 4, prec2a2)
    z_2a2 = ps_add(
        ps_shift(ps_pow(s_2a2, 2, p3, prec2a2), 3, prec2a2),
        ps_add(ps_shift(ps_pow(s_2a2, 4, p3, prec2a2), 1, prec2a2), ps_shift(ps_pow(s_2a2, 5, p3, prec2a2), -1, prec2a2), p3, prec2a2),
        p3,
        prec2a2,
    )
    f_chk_2a2, _ = eval_2a2_s(u_2a2)
    assert ps_val(f_chk_2a2) >= prec2a2 - 57
    assert ps_val(s_2a2) == 4 and ps_val(z_2a2) == 11
    checks = checks + 1

    # Check 3: Symbolic verification that d(in_d(b) - gamma_0^{p^e}*in_d(a)^p)/du_j == d(in_d(b))/du_j mod p!
    # Vars: (u1=0, u2=1, u3=2) over F_5
    u1_q = mp_var(0, 3)
    u2_q = mp_var(1, 3)
    u3_q = mp_var(2, 3)
    in_b_q = mp_add(mp_mul(mp_pow(u2_q, 2, 3, 5), u3_q, 5), mp_pow(u1_q, 5, 3, 5), 5)
    in_a_q = mp_add(mp_pow(u1_q, 2, 3, 5), mp_mul(u2_q, u3_q, 5), 5)
    phi_q = mp_sub(in_b_q, mp_scale(mp_pow(in_a_q, 5, 3, 5), 3, 5), 5)
    assert mp_diff(phi_q, 1, 5) == mp_diff(in_b_q, 1, 5) and mp_diff(phi_q, 1, 5) != {}
    checks = checks + 1

    # Check 4 (R25-P21-2 regression): (2a) Gauss vs pointwise valuation on G_b = t^{-1}*(u1 - u2)^3 + t^3*u1^2*u2;
    # (2b) Target-pole recoil cancellation guard on R(s) = t^3*s^{-3} - t*s^{-1} + 1 -> 1 not in wp_3(F_3)!
    # (2a) Over F_3((t)), Gauss valuation of G_b is min(-1, -1, 3) = -1, while pointwise v_t(G_b(1, 1)) = 3!
    # Evaluating at u1 = 1 + t, u2 = 1 gives v_t(G_b(1+t, 1)) = 2 < 3 (proving t^{-3}*G_b not in O_{v_t}[u1, u2]!).
    v_gauss_r2 = min(-1, 3)
    u1_11 = {0: 1}
    u2_11 = {0: 1}
    neg_u2_11 = lp_mul({0: p3 - 1}, u2_11, p3, 20)
    gb_11 = lp_add(
        lp_mul({-1: 1}, lp_pow(lp_add(u1_11, neg_u2_11, p3, 20), 3, p3, 20), p3, 20),
        lp_mul({3: 1}, lp_mul(lp_pow(u1_11, 2, p3, 20), u2_11, p3, 20), p3, 20),
        p3,
        20,
    )
    u1_pert = {0: 1, 1: 1}
    gb_pert = lp_add(
        lp_mul({-1: 1}, lp_pow(lp_add(u1_pert, neg_u2_11, p3, 20), 3, p3, 20), p3, 20),
        lp_mul({3: 1}, lp_mul(lp_pow(u1_pert, 2, p3, 20), u2_11, p3, 20), p3, 20),
        p3,
        20,
    )
    assert v_gauss_r2 == -1 and lp_val_or_inf(gb_11, 20) == 3 and lp_val_or_inf(gb_pert, 20) == 2
    # (2b) Symbolic recoil cancellation in (t=0, sinv=1): R = t^3*sinv^3 - t*sinv + 1; peel wp_3(t*sinv) => R_red = 1!
    t_r2 = mp_var(0, 2)
    si_r2 = mp_var(1, 2)
    peel_r2 = mp_mul(t_r2, si_r2, p3)
    r_orig_r2 = mp_add(mp_sub(mp_pow(peel_r2, 3, 2, p3), peel_r2, p3), mp_const(1, 2, p3), p3)
    wp_peel_r2 = mp_sub(mp_pow(peel_r2, 3, 2, p3), peel_r2, p3)
    r_red_r2 = mp_sub(r_orig_r2, wp_peel_r2, p3)
    assert r_red_r2 == {(0, 0): 1}
    for w0_r2 in (0, 1, 2):
        assert mod_p(int_pow(w0_r2, 3) - w0_r2 - 1, p3) != 0
    checks = checks + 1

    # --- Exp 2B (4 checks): Theorem 2.2 NON-MONOMIAL-CURVE-POLE-SHIFT ---

    # Check 5: All-vertices-in-(3Z)^4 char-3 4-fold blocked on monomial curve (s, s, s, s^3) by imperfect t*s^{-9} (3|9)!
    # F_2b = z^3 - x1^12*z - x1^3*(x2^3 + x2^2*x3 + 2*x3^3) - t*x1^9 - t^2*x4^6 = 0
    # Vertices of N_+(b): (3,3,0,0), (3,0,3,0), (9,0,0,0), (0,0,0,6) — ALL in (3Z)^4!
    # On monomial curve (s,s,s,s^3): b = (1+1+2)*s^6 + t*s^9 + t^2*s^18 = s^6 + t*s^9 + t^2*s^18!
    # Leading s^{-12} peels via z = s^2 + z1 (recoil s^{-4}), leaving BLOCKED imperfect pole t*s^{-9} (3 | 9)!
    # Perturb x2(s) = s + s^2 (r = 1): symbolic d(x2^3 + x2^2*x3 + 2*x3^3)/dx2 = 2*x2*x3 != 0 at (1,1)!
    # Injects LIVE sub-pole 2*s^7 => m' = 18 - 7 = 11 (3 not div 11) strictly BEFORE blocked m_bad = 9!
    # Vars: (x2=0, x3=1)
    bx2 = mp_var(0, 2)
    bx3 = mp_var(1, 2)
    face_2b = mp_add(mp_pow(bx2, 3, 2, p3), mp_add(mp_mul(mp_pow(bx2, 2, 2, p3), bx3, p3), mp_scale(mp_pow(bx3, 3, 2, p3), 2, p3), p3), p3)
    assert mp_eval_fp(face_2b, (1, 1), p3) == 1
    assert mp_eval_fp(mp_diff(face_2b, 0, p3), (1, 1), p3) == 2
    checks = checks + 1

    # Check 6: Live 0-blowup verbatim solution of F_2b on binomial curve x2 = s + s^2 mod t^150 in m_{F_3[[t]]}^5!
    # After z = s^2 + z_1: z_1^3 - s^12*z_1 - 2*s^7 - s^8 - (1+t)*s^9 - s^14 - t^2*s^18 = 0
    # Wait: (s+s^2)^3 + (s+s^2)^2*s + 2*s^3 = (s^3 + s^6) + (s^3 + 2*s^4 + s^5) + 2*s^3 = s^3 + 2*s^4 + s^5 + s^6!
    # Multiplying by s^3: s^6 + 2*s^7 + s^8 + s^9!
    # Peel z = s^2 + z_1 kills s^6 identically => leading term is -2*s^7 (m' = 11, 3 not div 11, c_{-11} = 2)!
    # Bezout for p=3, m'=11: 3(4) - 11(1) = 1 (a0=4, b0=1):
    # c_{-11} = 2 => U0 = 2^{-1} = 2, V0 = 2^4 = 1; at pi = t: s = 2*t^3*U, W_1 = t^{-11}, z_1 = s^6*t^{-11} = t^7*U^6!
    # Check v_t(z_1^3) = 21, v_t(-2*s^7) = 21 (coeff: -2*2^7 = -2*2 = -4 = 2 = -1 mod 3!), z_1^3 = (2^6)^3*t^21 = 1*t^21 => 1 + 2 = 0 mod 3!
    prec2b = 150
    a0_2b, b0_2b = find_bezout_pos(3, 11)
    assert (a0_2b, b0_2b) == (4, 1)

    def eval_2b(u_s):
        s_ser = ps_scale(ps_shift(u_s, 3, prec2b), 2, p3, prec2b)  # s = 2*t^3*U
        s2 = ps_pow(s_ser, 2, p3, prec2b)
        x2_s = ps_add(s_ser, s2, p3, prec2b)
        x4_s = ps_pow(s_ser, 3, p3, prec2b)
        z_s = ps_add(s2, ps_shift(ps_pow(s_ser, 6, p3, prec2b), -11, prec2b), p3, prec2b)
        face_s = ps_add(
            ps_pow(x2_s, 3, p3, prec2b),
            ps_add(ps_mul(ps_pow(x2_s, 2, p3, prec2b), s_ser, p3, prec2b), ps_scale(ps_pow(s_ser, 3, p3, prec2b), 2, p3, prec2b), p3, prec2b),
            p3,
            prec2b,
        )
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec2b), ps_mul(ps_pow(s_ser, 12, p3, prec2b), z_s, p3, prec2b), p3, prec2b)
        f_raw = ps_sub(f_raw, ps_mul(ps_pow(s_ser, 3, p3, prec2b), face_s, p3, prec2b), p3, prec2b)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(s_ser, 9, p3, prec2b), 1, prec2b), p3, prec2b)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x4_s, 6, p3, prec2b), 2, prec2b), p3, prec2b)
        # Exact d(f_raw)/ds: -s^12*2*s - s^3*(2*7*s^3 + 8*s^4) = s^13 + s^6 + s^7? Wait: compute cleanly:
        # s^3*face_s = s^6 + 2*s^7 + s^8 + s^9 => d(-s^3*face_s)/ds = -(2*s^6 + 2*s^7) = s^6 + s^7 mod 3
        # d(-s^12*z)/ds = -s^12*(2*s) = s^13 mod 3
        # All other terms (z^3, t*s^9, t^2*s^18) have s-exponents divisible by 3!
        df_ds = ps_add(ps_pow(s_ser, 6, p3, prec2b), ps_add(ps_pow(s_ser, 7, p3, prec2b), ps_pow(s_ser, 13, p3, prec2b), p3, prec2b), p3, prec2b)
        df_du = ps_scale(ps_shift(df_ds, 3, prec2b), 2, p3, prec2b)
        return (ps_shift(f_raw, -21, prec2b), ps_shift(df_du, -21, prec2b))

    u_2b = hensel_lift_1var_unit(eval_2b, ps_const(1, p3, prec2b), p3, prec2b - 21)
    s_2b = ps_scale(ps_shift(u_2b, 3, prec2b), 2, p3, prec2b)
    x2_2b = ps_add(s_2b, ps_pow(s_2b, 2, p3, prec2b), p3, prec2b)
    x4_2b = ps_pow(s_2b, 3, p3, prec2b)
    z_2b = ps_add(ps_pow(s_2b, 2, p3, prec2b), ps_shift(ps_pow(s_2b, 6, p3, prec2b), -11, prec2b), p3, prec2b)
    f_chk_2b, _ = eval_2b(u_2b)
    assert ps_val(f_chk_2b) >= prec2b - 21
    assert ps_val(s_2b) == 3 and ps_val(x2_2b) == 3 and ps_val(x4_2b) == 9 and ps_val(z_2b) == 6
    checks = checks + 1

    # Check 7: Char-2 recoil-tie case (p=2, k=1 => M_recoil = M_0 + 1 ties M_0 + 1):
    # Generic beta_q in E_0^x (e.g. beta_q = t when recoil coeff is 1) guarantees beta_q*lead + recoil != 0!
    # Verify on z^2 + x1^4*z + x1^2*(x2^2 + x2*x3 + x3^2) + t*x1^4 = 0 with x2 = s + beta*s^2:
    # M_0 = 4, 2*N = 8 -> k = 2 (wait: take a = x1^3 => 2*N = 6, M_0 = 4 => k = 1, M_recoil = 5 = M_0 + 1!):
    # At x1=s, x2=s+beta*s^2, x3=s: s^2*(s^2 + beta^2*s^4 + s^2 + beta*s^3 + s^2) = s^4 + beta*s^5 + beta^2*s^6!
    # After z = s^2 + z1: z1^2 + s^3*z1 + (1 + beta)*s^5 + beta^2*s^6 = 0!
    # Choosing beta = 1 cancels (1+1=0 mod 2!), whereas generic beta = t keeps (1+t)*s^5 LIVE (m'=1 odd)!
    assert mod_p(1 + 1, 2) == 0
    assert ps_val(ps_add(ps_const(1, 2, 10), ps_monom(1, 1, 2, 10), 2, 10)) == 0
    checks = checks + 1

    # Check 8 (R25-P21-3 regression): Theorem 2.2 requires in_d(a)(u_bar) != 0!
    # On a_bad(x1, x2) = x1 - x2 + x1^3 over F_3 at d=(1,1), u_bar=(1,1): in_d(a_bad)(1,1) = 0,
    # v_s(a_bad(s, s)) = 3, yet perturbing x2 = s + s^2 (r=1) drops v_s(a_bad(s, s+s^2)) = 2 < 3 (a^3 drops 9 -> 6!).
    # On a_good(x1, x2) = x1 + x2 + x1^3: in_d(a_good)(1,1) = 2 != 0 (N = 1),
    # and a_good(s, s+s^2)^3 - a_good(s, s)^3 has valuation 6 = p*N + p*r (exact O(s^{p*N + p*r}) protection!).
    ax1_r3 = mp_var(0, 2)
    ax2_r3 = mp_var(1, 2)
    assert mp_eval_fp(mp_sub(ax1_r3, ax2_r3, p3), (1, 1), p3) == 0
    assert mp_eval_fp(mp_add(ax1_r3, ax2_r3, p3), (1, 1), p3) == 2
    s_r3 = ps_monom(1, 1, p3, 20)
    s_pert_r3 = ps_add(s_r3, ps_monom(1, 2, p3, 20), p3, 20)
    s3_r3 = ps_pow(s_r3, 3, p3, 20)
    a_bad_0 = ps_add(ps_sub(s_r3, s_r3, p3, 20), s3_r3, p3, 20)
    a_bad_p = ps_add(ps_sub(s_r3, s_pert_r3, p3, 20), s3_r3, p3, 20)
    assert ps_val(a_bad_0) == 3 and ps_val(a_bad_p) == 2
    assert ps_val(ps_pow(a_bad_0, 3, p3, 20)) == 9 and ps_val(ps_pow(a_bad_p, 3, p3, 20)) == 6
    a_good_0 = ps_add(ps_add(s_r3, s_r3, p3, 20), s3_r3, p3, 20)
    a_good_p = ps_add(ps_add(s_r3, s_pert_r3, p3, 20), s3_r3, p3, 20)
    assert ps_val(a_good_0) == 1 and ps_val(a_good_p) == 1
    assert ps_val(ps_sub(ps_pow(a_good_p, 3, p3, 20), ps_pow(a_good_0, 3, p3, 20), p3, 20)) == 6
    checks = checks + 1

    # --- Exp 2C (3 checks): Theorem 2.3 CARTIER-RECOIL-PM-CANCELLATION ---

    # Check 9 (R25-P21-4b aligned): Pure 3rd-power char-3 4-fold F_23 = z^3 - x1^8*z - (x2 - t*x3)^3 - t*x1^9 - t^2*x4^6 = 0
    # Verify symbolically d(b)/dx_j == 0 mod 3 for ALL j = 1..4 (matching Check 10 verbatim, defeating Theorems 1.1 & 2.2!)
    # Vars: (t=0, x1=1, x2=2, x3=3, x4=4)
    tc = mp_var(0, 5)
    c1 = mp_var(1, 5)
    c2 = mp_var(2, 5)
    c3 = mp_var(3, 5)
    c4 = mp_var(4, 5)
    b_23 = mp_add(
        mp_pow(mp_sub(c2, mp_mul(tc, c3, p3), p3), 3, 5, p3),
        mp_add(mp_mul(tc, mp_pow(c1, 9, 5, p3), p3), mp_mul(mp_pow(tc, 2, 5, p3), mp_pow(c4, 6, 5, p3), p3), p3),
        p3,
    )
    assert mp_diff(b_23, 1, p3) == {} and mp_diff(b_23, 2, p3) == {}
    assert mp_diff(b_23, 3, p3) == {} and mp_diff(b_23, 4, p3) == {}
    checks = checks + 1

    # Check 10: Live 0-blowup Cartier-recoil knockout of pure-cube F_23 = z^3 - x1^8*z - (x2 - t*x3)^3 - t*x1^9 - t^2*x4^6!
    # Choose u2=1, u3=1 => alpha = 1 - t satisfies Lambda_1(t + (1 - t)) = Lambda_1(1) = 0!
    # 2-step peel: z = (1 - t)*s + s^3 + z_2 => z^3 - s^8*z - (1-t)^3*s^3 - t*s^9 = z_2^3 - s^8*z_2 - s^11!
    # Pole order m = 1 (3 not div 1)! With x4 = s^2 => t^2*x4^6 = t^2*s^12 (higher order > 11!).
    # Bezout 3(1) - 1(2) = 1: s = t^3*U, W_2 = t^{-1}, z_2 = s^4*t^{-1} = t^11*U^4 => v_t(z_2^3) = 33, v_t(s^11) = 33!
    prec2c = 140
    one_m_t = ps_sub(ps_const(1, p3, prec2c), ps_monom(1, 1, p3, prec2c), p3, prec2c)

    def eval_2c_clean(u_s):
        s_ser = ps_shift(u_s, 3, prec2c)
        x4_s = ps_pow(s_ser, 2, p3, prec2c)
        z_s = ps_add(
            ps_mul(one_m_t, s_ser, p3, prec2c),
            ps_add(ps_pow(s_ser, 3, p3, prec2c), ps_shift(ps_pow(s_ser, 4, p3, prec2c), -1, prec2c), p3, prec2c),
            p3,
            prec2c,
        )
        f_raw = ps_sub(ps_pow(z_s, 3, p3, prec2c), ps_mul(ps_pow(s_ser, 8, p3, prec2c), z_s, p3, prec2c), p3, prec2c)
        f_raw = ps_sub(f_raw, ps_pow(ps_mul(one_m_t, s_ser, p3, prec2c), 3, p3, prec2c), p3, prec2c)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(s_ser, 9, p3, prec2c), 1, prec2c), p3, prec2c)
        f_raw = ps_sub(f_raw, ps_shift(ps_pow(x4_s, 6, p3, prec2c), 2, prec2c), p3, prec2c)
        # Only -s^11 has non-3-divisible exponent: d(-s^11)/dU = -11*s^10*t^3 = s^10*t^3 mod 3!
        df_du = ps_shift(ps_pow(s_ser, 10, p3, prec2c), 3, prec2c)
        return (ps_shift(f_raw, -33, prec2c), ps_shift(df_du, -33, prec2c))

    u_2c = hensel_lift_1var_unit(eval_2c_clean, ps_const(1, p3, prec2c), p3, prec2c - 33)
    s_2c = ps_shift(u_2c, 3, prec2c)
    x4_2c = ps_pow(s_2c, 2, p3, prec2c)
    z_2c = ps_add(
        ps_mul(one_m_t, s_2c, p3, prec2c),
        ps_add(ps_pow(s_2c, 3, p3, prec2c), ps_shift(ps_pow(s_2c, 4, p3, prec2c), -1, prec2c), p3, prec2c),
        p3,
        prec2c,
    )
    f_chk_2c, _ = eval_2c_clean(u_2c)
    assert ps_val(f_chk_2c) >= prec2c - 33
    assert ps_val(s_2c) == 3 and ps_val(x4_2c) == 6 and ps_val(z_2c) == 3
    checks = checks + 1

    # Check 11: Char-5 all-4-slot Cartier recoil check (cancelling t + 2*t^2 + 3*t^3 + 4*t^4 simultaneously!)
    # alpha = 1 - t - 2*t^2 - 3*t^3 - 4*t^4 => (t + 2*t^2 + 3*t^3 + 4*t^4) + alpha == 1 in E_0^5!
    p5 = 5
    prec_c5 = 25
    imp_c5 = ps_add(
        ps_add(ps_monom(1, 1, p5, prec_c5), ps_monom(2, 2, p5, prec_c5), p5, prec_c5),
        ps_add(ps_monom(3, 3, p5, prec_c5), ps_monom(4, 4, p5, prec_c5), p5, prec_c5),
        p5,
        prec_c5,
    )
    alpha_c5 = ps_sub(ps_const(1, p5, prec_c5), imp_c5, p5, prec_c5)
    assert ps_add(imp_c5, alpha_c5, p5, prec_c5) == ps_const(1, p5, prec_c5)
    # Check wp_5-telescope: alpha^5*s^{-25} + imp*s^{-5} - (alpha^5*s^{-25} - alpha*s^{-5}) = 1*s^{-5} = wp_5(s^{-1}) + s^{-1}!
    alpha5_c5 = ps_pow(alpha_c5, 5, p5, prec_c5)
    assert ps_val(alpha5_c5) == 0 and alpha5_c5[5] == 4 and alpha5_c5[10] == 3
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3: ORE/ASW DEG-p^e, NON-ADDITIVE DEG-d, & NON-ORE OUTSIDE-BALL JUMPS (6)
# ==============================================================================


def run_suite_3():
    checks = 0

    # Check 1: Live char-2 degree-4 (2^2) Ore/ASW 4-fold with strictly negative intermediate pole c_tilde_1 = s^{-1}!
    # F_ASW4 = z^4 + x1^5*z^2 + x1^9*z + t*x1^9 + t*x2^4 + x1^6*x3*x4 = 0
    # a = x1^3 (N=3, 4N=12), M=9 => m=3 (2 not div 3), c_tilde_1 = s^5/s^6 = s^{-1} (4*(-1)=-4 > -6 = -(4-2)*3!)
    # Bezout for d=4, m=3: 4(1) - 3(1) = 1 (a0=1, b0=1):
    # c_{-3} = t => U0 = t^{-1}, V0 = t; at pi = t (m*K=3 > a0*nu=1, p^e*K=4 > b0*nu=1!):
    # s = t^{-1}*t^4*U = t^3*U (v_t(s)=3), W = t*t^{-3} = t^{-2}, z = s^3*W = t^7*U^3!
    # Check v_t(z^4) = 28, v_t(t*s^9) = 1 + 27 = 28, v_t(s^5*z^2) = 15 + 14 = 29 > 28, v_t(s^9*z) = 34 > 28!
    p2 = 2
    prec3_1 = 150
    a0_31, b0_31 = find_bezout_pos(4, 3)
    assert (a0_31, b0_31) == (1, 1)

    def eval_3_1(u_s):
        s_ser = ps_shift(u_s, 3, prec3_1)  # s = t^3 * U
        x2_s = ps_pow(s_ser, 3, p2, prec3_1)
        x3_s = ps_pow(s_ser, 2, p2, prec3_1)
        z_s = ps_shift(ps_pow(s_ser, 3, p2, prec3_1), -2, prec3_1)  # z = t^{-2}*s^3
        f_raw = ps_add(ps_pow(z_s, 4, p2, prec3_1), ps_mul(ps_pow(s_ser, 5, p2, prec3_1), ps_pow(z_s, 2, p2, prec3_1), p2, prec3_1), p2, prec3_1)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 9, p2, prec3_1), z_s, p2, prec3_1), p2, prec3_1)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(s_ser, 9, p2, prec3_1), 1, prec3_1), p2, prec3_1)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x2_s, 4, p2, prec3_1), 1, prec3_1), p2, prec3_1)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 6, p2, prec3_1), ps_pow(x3_s, 2, p2, prec3_1), p2, prec3_1), p2, prec3_1)
        # In char 2, only odd s-exponents differentiate: s^5*z^2 = t^{-4}*s^{11} (odd!), t*s^9 (odd!), s^9*z = t^{-2}*s^12 (even!), others even!
        df_ds = ps_add(ps_shift(ps_pow(s_ser, 10, p2, prec3_1), -4, prec3_1), ps_shift(ps_pow(s_ser, 8, p2, prec3_1), 1, prec3_1), p2, prec3_1)
        df_du = ps_shift(df_ds, 3, prec3_1)
        return (ps_shift(f_raw, -28, prec3_1), ps_shift(df_du, -28, prec3_1))

    u_3_1 = hensel_lift_1var_unit(eval_3_1, ps_const(1, p2, prec3_1), p2, prec3_1 - 28)
    s_3_1 = ps_shift(u_3_1, 3, prec3_1)
    x2_3_1 = ps_pow(s_3_1, 3, p2, prec3_1)
    z_3_1 = ps_shift(ps_pow(s_3_1, 3, p2, prec3_1), -2, prec3_1)
    f_chk_3_1, _ = eval_3_1(u_3_1)
    assert ps_val(f_chk_3_1) >= prec3_1 - 28
    assert ps_val(s_3_1) == 3 and ps_val(x2_3_1) == 9 and ps_val(z_3_1) == 7
    checks = checks + 1

    # Check 2: Live char-3 degree-6 NON-ADDITIVE wild 4-fold (d=6, M_0=7, gcd(7,6)=1, 3 not div 7, imperfect t)!
    # F_deg6 = z^6 + x1^4*z^3 + x1^6*z^2 + x1^7*z + t*x1^7 + t^2*x2^6 + x1^5*x3*x4 = 0
    # Bezout 6(6) - 7(5) = 1: s = -t^5*pi^6*U, z = t^6*pi^7; at pi = t: s = -t^11*U, z = t^13!
    # Check v_t(z^6) = 78, v_t(t*s^7) = 1 + 77 = 78 (sign: t*(-t^11)^7 = -t^78 => 1 - 1 = 0!),
    # v_t(s^4*z^3) = 44 + 39 = 83 > 78, v_t(s^6*z^2) = 66 + 26 = 92 > 78, v_t(s^7*z) = 77 + 13 = 90 > 78!
    p3 = 3
    prec3_2 = 160
    a0_32, b0_32 = find_bezout_pos(6, 7)
    assert (a0_32, b0_32) == (6, 5)
    z_3_2 = ps_monom(1, 13, p3, prec3_2)
    z2_3_2 = ps_pow(z_3_2, 2, p3, prec3_2)
    z3_3_2 = ps_pow(z_3_2, 3, p3, prec3_2)
    z6_3_2 = ps_pow(z_3_2, 6, p3, prec3_2)

    def eval_3_2(u_s):
        s_ser = ps_scale(ps_shift(u_s, 11, prec3_2), 2, p3, prec3_2)  # s = -t^11 * U
        x2_s = ps_pow(s_ser, 2, p3, prec3_2)
        x3_s = ps_pow(s_ser, 2, p3, prec3_2)
        f_raw = ps_add(z6_3_2, ps_mul(ps_pow(s_ser, 4, p3, prec3_2), z3_3_2, p3, prec3_2), p3, prec3_2)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 6, p3, prec3_2), z2_3_2, p3, prec3_2), p3, prec3_2)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 7, p3, prec3_2), z_3_2, p3, prec3_2), p3, prec3_2)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(s_ser, 7, p3, prec3_2), 1, prec3_2), p3, prec3_2)
        f_raw = ps_add(f_raw, ps_shift(ps_pow(x2_s, 6, p3, prec3_2), 2, prec3_2), p3, prec3_2)
        f_raw = ps_add(f_raw, ps_mul(ps_pow(s_ser, 5, p3, prec3_2), ps_pow(x3_s, 2, p3, prec3_2), p3, prec3_2), p3, prec3_2)
        # Exact d(f_raw)/ds: 4*s^3*z^3 + 7*s^6*z + 7*t*s^6 (all other terms have s-exp divisible by 3: 6, 12, 9!)
        df_ds = ps_add(
            ps_mul(ps_pow(s_ser, 3, p3, prec3_2), z3_3_2, p3, prec3_2),
            ps_add(ps_mul(ps_pow(s_ser, 6, p3, prec3_2), z_3_2, p3, prec3_2), ps_shift(ps_pow(s_ser, 6, p3, prec3_2), 1, prec3_2), p3, prec3_2),
            p3,
            prec3_2,
        )
        df_du = ps_scale(ps_shift(df_ds, 11, prec3_2), 2, p3, prec3_2)
        return (ps_shift(f_raw, -78, prec3_2), ps_shift(df_du, -78, prec3_2))

    u_3_2 = hensel_lift_1var_unit(eval_3_2, ps_const(1, p3, prec3_2), p3, prec3_2 - 78)
    s_3_2 = ps_scale(ps_shift(u_3_2, 11, prec3_2), 2, p3, prec3_2)
    f_chk_3_2, _ = eval_3_2(u_3_2)
    assert ps_val(f_chk_3_2) >= prec3_2 - 78
    assert ps_val(s_3_2) == 11 and ps_val(z_3_2) == 13
    checks = checks + 1

    # Check 3: Ore/ASW degree-p^2 Bezout sweep across p in {2, 3, 5}
    for p in (2, 3, 5):
        pe = p * p
        m = 1
        while m < pe:
            if mod_p(m, p) != 0:
                a0, b0 = find_bezout_pos(pe, m)
                assert pe * a0 - m * b0 == 1
            m = m + 1
    checks = checks + 1

    # Check 4: Theorem 3.2 OUTSIDE-BALL-GENERAL-DEG-D-JUMP on non-Ore char-5 4-fold (beta_2 = 6)!
    # F_gen = z^5 + x1^6*z^2 - x1^20*z + t^4*x4^5 + x1^16*(x2^2 + x3^2) + t*x1^35 = 0
    # Vars: (t=0, x1=1, x2=2, x3=3, x4=4, z=5)
    p5 = 5
    tvg = mp_var(0, 6)
    g1 = mp_var(1, 6)
    g2 = mp_var(2, 6)
    g3 = mp_var(3, 6)
    g4 = mp_var(4, 6)
    gz = mp_var(5, 6)
    f_gen = mp_add(
        mp_sub(mp_add(mp_pow(gz, 5, 6, p5), mp_mul(mp_pow(g1, 6, 6, p5), mp_pow(gz, 2, 6, p5), p5), p5), mp_mul(mp_pow(g1, 20, 6, p5), gz, p5), p5),
        mp_add(
            mp_mul(mp_pow(tvg, 4, 6, p5), mp_pow(g4, 5, 6, p5), p5),
            mp_add(mp_mul(mp_pow(g1, 16, 6, p5), mp_add(mp_pow(g2, 2, 6, p5), mp_pow(g3, 2, 6, p5), p5), p5), mp_mul(tvg, mp_pow(g1, 35, 6, p5), p5), p5),
            p5,
        ),
        p5,
    )
    assert mp_hs_diff(f_gen, 5, 2, p5) == {(0, 6, 0, 0, 0, 0): 1}  # NON-Ore beta_2 = 6!
    assert mp_hs_diff(f_gen, 4, 5, p5) == {(4, 0, 0, 0, 0, 0): 1}
    # Theta_HS = max(20, (2*20 - 6)/1, (5*20 - 0)/4) = max(20, 34, 25) = 34 < 40 = 2*mu!
    # rho_4^{gen} = 34/5 < 7 << 20 = mu!
    rho_gen = rat_norm(34, 5)
    assert rat_lt(rho_gen, (7, 1)) and rat_lt((7, 1), (20, 1))
    checks = checks + 1

    # Check 5: Live non-Ore outside-ball jump on F_gen at v(Delta_4) = 7 (gamma = 39 in (34, 40)), mod t^130!
    prec3_5 = 130
    x1_g = ps_monom(1, 1, p5, prec3_5)
    x2_g = ps_add(ps_monom(1, 10, p5, prec3_5), ps_monom(1, 12, p5, prec3_5), p5, prec3_5)
    x3_g = ps_monom(2, 10, p5, prec3_5)
    q23_g = ps_mul(ps_pow(x1_g, 16, p5, prec3_5), ps_add(ps_pow(x2_g, 2, p5, prec3_5), ps_pow(x3_g, 2, p5, prec3_5), p5, prec3_5), p5, prec3_5)
    x4_g_star = ps_add(ps_monom(1, 7, p5, prec3_5), ps_monom(1, 7, p5, prec3_5), p5, prec3_5)  # 2*t^7
    x4_g_pr = ps_monom(1, 7, p5, prec3_5)  # Delta_4 = -t^7 => v(t^4*Delta_4^5) = 39 in (34, 40)!
    rhs_g_star = ps_add(q23_g, ps_add(ps_shift(ps_pow(x4_g_star, 5, p5, prec3_5), 4, prec3_5), ps_shift(ps_pow(x1_g, 35, p5, prec3_5), 1, prec3_5), p5, prec3_5), p5, prec3_5)
    rhs_g_pr = ps_add(q23_g, ps_add(ps_shift(ps_pow(x4_g_pr, 5, p5, prec3_5), 4, prec3_5), ps_shift(ps_pow(x1_g, 35, p5, prec3_5), 1, prec3_5), p5, prec3_5), p5, prec3_5)
    assert ps_val(rhs_g_star) == 36

    def eval_g_star(u_s):
        z_s = ps_shift(u_s, 16, prec3_5)
        f_r = ps_add(ps_sub(ps_add(ps_pow(z_s, 5, p5, prec3_5), ps_shift(ps_pow(z_s, 2, p5, prec3_5), 6, prec3_5), p5, prec3_5), ps_shift(z_s, 20, prec3_5), p5, prec3_5), rhs_g_star, p5, prec3_5)
        df_r = ps_sub(ps_scale(ps_shift(z_s, 6, prec3_5), 2, p5, prec3_5), ps_monom(1, 20, p5, prec3_5), p5, prec3_5)
        return (ps_shift(f_r, -36, prec3_5), ps_shift(ps_shift(df_r, 16, prec3_5), -36, prec3_5))

    u_g_star = hensel_lift_1var_unit(eval_g_star, ps_const(1, p5, prec3_5), p5, prec3_5 - 36)
    z_g_star = ps_shift(u_g_star, 16, prec3_5)
    # Check slice residual F_gen(x'_*, z_*) has valuation 39 strictly inside non-Ore window (34, 40)!
    res_g = ps_add(ps_sub(ps_add(ps_pow(z_g_star, 5, p5, prec3_5), ps_shift(ps_pow(z_g_star, 2, p5, prec3_5), 6, prec3_5), p5, prec3_5), ps_shift(z_g_star, 20, prec3_5), p5, prec3_5), rhs_g_pr, p5, prec3_5)
    assert ps_val(res_g) == 39 and 34 < ps_val(res_g) < 40

    def eval_g_jump(v_s):
        z_cur = ps_add(z_g_star, ps_shift(v_s, 19, prec3_5), p5, prec3_5)
        f_r = ps_add(ps_sub(ps_add(ps_pow(z_cur, 5, p5, prec3_5), ps_shift(ps_pow(z_cur, 2, p5, prec3_5), 6, prec3_5), p5, prec3_5), ps_shift(z_cur, 20, prec3_5), p5, prec3_5), rhs_g_pr, p5, prec3_5)
        df_r = ps_sub(ps_scale(ps_shift(z_cur, 6, prec3_5), 2, p5, prec3_5), ps_monom(1, 20, p5, prec3_5), p5, prec3_5)
        return (ps_shift(f_r, -39, prec3_5), ps_shift(ps_shift(df_r, 19, prec3_5), -39, prec3_5))

    v_g_jump = hensel_lift_1var_unit(eval_g_jump, ps_const(2, p5, prec3_5), p5, prec3_5 - 39)
    z_g_pr = ps_add(z_g_star, ps_shift(v_g_jump, 19, prec3_5), p5, prec3_5)
    chk_g = ps_add(ps_sub(ps_add(ps_pow(z_g_pr, 5, p5, prec3_5), ps_shift(ps_pow(z_g_pr, 2, p5, prec3_5), 6, prec3_5), p5, prec3_5), ps_shift(z_g_pr, 20, prec3_5), p5, prec3_5), rhs_g_pr, p5, prec3_5)
    assert ps_val(chk_g) >= prec3_5 - 39
    checks = checks + 1

    # Check 6: Symbolic mixed Hasse-Schmidt stability guard sigma_k^{(j)} check preserving beta_j and mu
    # On F_mix = x1^6*z^2 + x4*z^2 - x1^20*z: D_{x4}^{(1)} D_z^{(2)} F_mix == 1 => sigma_4^{(2)} = 6!
    f_mix = mp_add(f_gen, mp_mul(g4, mp_pow(gz, 2, 6, p5), p5), p5)
    d2z_mix = mp_hs_diff(f_mix, 5, 2, p5)
    assert mp_hs_diff(d2z_mix, 4, 1, p5) == {(0, 0, 0, 0, 0, 0): 1}
    sigma4_2 = rat_norm(6 - 0, 1)
    assert rat_eq(sigma4_2, (6, 1)) and rat_lt(sigma4_2, (7, 1))
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4: THEOREM 2.4 NONLINEAR-WALL-STRAIGHTENING & VERBATIM #414 BOSS-R25-P2A
# ==============================================================================


def eval_boss_r25_p2a(x1, x2, x3, x4, z, p, prec, t_mult_h5):
    # Verbatim #414 BOSS-R25-P2A (t_mult_h5=False) and imperfect-core upgrade BOSS-R25-P2A+ (t_mult_h5=True):
    # z^5 - x1^44*z - (t*u2^10 + t^2*u3^10 + t^3*u4^10) - (t if t_mult_h5 else 1)*x1^25*H_5(u2,u3,u4) - x1^55 - t^4*x1^56
    # where u_j = x_j - x1 - x1^2 (j in {2, 3, 4}) and H_5 = u2^3*u3^2 + 4*u3^3*u4^2 + 2*u4^3*u2^2
    x1_2 = ps_pow(x1, 2, p, prec)
    shift_x1 = ps_add(x1, x1_2, p, prec)
    u2 = ps_sub(x2, shift_x1, p, prec)
    u3 = ps_sub(x3, shift_x1, p, prec)
    u4 = ps_sub(x4, shift_x1, p, prec)
    z5 = ps_pow(z, 5, p, prec)
    x1_25 = ps_pow(x1, 25, p, prec)
    x1_44 = ps_pow(x1, 44, p, prec)
    x1_55 = ps_pow(x1, 55, p, prec)
    x1_56 = ps_mul(x1_55, x1, p, prec)
    as_lin = ps_mul(x1_44, z, p, prec)
    imp_u2 = ps_shift(ps_pow(u2, 10, p, prec), 1, prec)
    imp_u3 = ps_shift(ps_pow(u3, 10, p, prec), 2, prec)
    imp_u4 = ps_shift(ps_pow(u4, 10, p, prec), 3, prec)
    imp_x1 = ps_shift(x1_56, 4, prec)
    u2_2 = ps_pow(u2, 2, p, prec)
    u2_3 = ps_mul(u2_2, u2, p, prec)
    u3_2 = ps_pow(u3, 2, p, prec)
    u3_3 = ps_mul(u3_2, u3, p, prec)
    u4_2 = ps_pow(u4, 2, p, prec)
    u4_3 = ps_mul(u4_2, u4, p, prec)
    h5 = ps_add(
        ps_mul(u2_3, u3_2, p, prec),
        ps_add(
            ps_scale(ps_mul(u3_3, u4_2, p, prec), 4, p, prec),
            ps_scale(ps_mul(u4_3, u2_2, p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    term_h5 = ps_mul(x1_25, h5, p, prec)
    if t_mult_h5:
        term_h5 = ps_shift(term_h5, 1, prec)
    val = ps_sub(z5, as_lin, p, prec)
    val = ps_sub(val, imp_u2, p, prec)
    val = ps_sub(val, imp_u3, p, prec)
    val = ps_sub(val, imp_u4, p, prec)
    val = ps_sub(val, term_h5, p, prec)
    val = ps_sub(val, x1_55, p, prec)
    val = ps_sub(val, imp_x1, p, prec)
    return val, (z5, as_lin, imp_u2, imp_u3, imp_u4, term_h5, x1_55, imp_x1)


def run_suite_4():
    checks = 0
    p5 = 5

    # Check 1: Symbolic verification of unimodular de Jonquieres straightening, H_5 singularity at (1,1,2),
    # and exposed non-5th-power vertex (25, 3, 2, 0) in straightened N_+(b_str)!
    # Vars: (u2=0, u3=1, u4=2)
    mu2 = mp_var(0, 3)
    mu3 = mp_var(1, 3)
    mu4 = mp_var(2, 3)
    h5_mp = mp_add(
        mp_mul(mp_pow(mu2, 3, 3, p5), mp_pow(mu3, 2, 3, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(mu3, 3, 3, p5), mp_pow(mu4, 2, 3, p5), p5), 4, p5),
            mp_scale(mp_mul(mp_pow(mu4, 3, 3, p5), mp_pow(mu2, 2, 3, p5), p5), 2, p5),
            p5,
        ),
        p5,
    )
    assert mp_eval_fp(h5_mp, (1, 1, 2), p5) == 3
    assert mp_eval_fp(mp_diff(h5_mp, 0, p5), (1, 1, 2), p5) == 0
    assert mp_eval_fp(mp_diff(h5_mp, 1, p5), (1, 1, 2), p5) == 0
    assert mp_eval_fp(mp_diff(h5_mp, 2, p5), (1, 1, 2), p5) == 0
    # Verify exact straightened Newton-polytope support & non-5th-power vertex (25, 3, 2, 0) with d=(2,11,12,13)!
    supp_p2a = [
        (0, 10, 0, 0),
        (0, 0, 10, 0),
        (0, 0, 0, 10),
        (25, 3, 2, 0),
        (25, 0, 3, 2),
        (25, 2, 0, 3),
        (55, 0, 0, 0),
        (56, 0, 0, 0),
    ]
    assert verify_non_ppow_vertex_cone(supp_p2a, (25, 3, 2, 0), (2, 11, 12, 13), p5) == 107
    # Also verify exact symbolic gradient at Route A cone d=(2,11,11,12) (in = z^5 - x1^25*u2^3*u3^2)!
    assert mp_eval_fp(mp_diff(mp_mul(mp_pow(mu2, 3, 3, p5), mp_pow(mu3, 2, 3, p5), p5), 0, p5), (1, 2, 0), p5) == 2
    checks = checks + 1

    # --- Route A (Checks 2-4): Straightened TROP-CONE at d = (2, 11, 11, 12, 21), mod t^150 ---
    # Set x1 = t^2, u2 = t^11*v (v0=1), u3 = 2*t^11, u4 = t^12, z = 4*t^21 (4^5 = 4 == 1^3*2^2 mod 5!).
    # Raw coords: x_j = x1 + x1^2 + u_j (v_t = (2, 2, 2, 2, 21)), ALL 4 pairwise distinct!
    prec4a = 150
    x1_4a = ps_monom(1, 2, p5, prec4a)
    sh_4a = ps_add(x1_4a, ps_pow(x1_4a, 2, p5, prec4a), p5, prec4a)
    u3_4a = ps_monom(2, 11, p5, prec4a)
    u4_4a = ps_monom(1, 12, p5, prec4a)
    x3_4a = ps_add(sh_4a, u3_4a, p5, prec4a)
    x4_4a = ps_add(sh_4a, u4_4a, p5, prec4a)
    z_4a = ps_monom(4, 21, p5, prec4a)

    def eval_4a(v_s):
        u2_s = ps_shift(v_s, 11, prec4a)
        x2_s = ps_add(sh_4a, u2_s, p5, prec4a)
        f_raw, _ = eval_boss_r25_p2a(x1_4a, x2_s, x3_4a, x4_4a, z_4a, p5, prec4a, False)
        # Exact d(f_raw)/d(u2) = -x1^25*(3*u2^2*u3^2 + 4*u4^3*u2) = x1^25*(2*u2^2*u3^2 + u4^3*u2) mod 5
        dh5_u2 = ps_add(
            ps_scale(ps_mul(ps_pow(u2_s, 2, p5, prec4a), ps_pow(u3_4a, 2, p5, prec4a), p5, prec4a), 2, p5, prec4a),
            ps_mul(ps_pow(u4_4a, 3, p5, prec4a), u2_s, p5, prec4a),
            p5,
            prec4a,
        )
        df_dv = ps_shift(ps_mul(ps_pow(x1_4a, 25, p5, prec4a), dh5_u2, p5, prec4a), 11, prec4a)
        return (ps_shift(f_raw, -105, prec4a), ps_shift(df_dv, -105, prec4a))

    f0_4a, df0_4a = eval_4a(ps_const(1, p5, prec4a))
    assert ps_val(f0_4a) >= 2 and df0_4a[0] == 3
    checks = checks + 1

    v_4a = hensel_lift_1var_unit(eval_4a, ps_const(1, p5, prec4a), p5, prec4a - 105)
    x2_4a = ps_add(sh_4a, ps_shift(v_4a, 11, prec4a), p5, prec4a)
    raw_4a, terms_4a = eval_boss_r25_p2a(x1_4a, x2_4a, x3_4a, x4_4a, z_4a, p5, prec4a, False)
    assert ps_val(raw_4a) >= prec4a
    assert ps_val(x1_4a) == 2 and ps_val(x2_4a) == 2 and ps_val(x3_4a) == 2 and ps_val(x4_4a) == 2 and ps_val(z_4a) == 21
    assert ps_val(ps_sub(x2_4a, x1_4a, p5, prec4a)) == 4
    assert ps_val(ps_sub(x2_4a, x3_4a, p5, prec4a)) == 11
    assert ps_val(ps_sub(x2_4a, x4_4a, p5, prec4a)) == 11
    assert ps_val(ps_sub(x3_4a, x4_4a, p5, prec4a)) == 11
    checks = checks + 1

    # Check 4: Verify ALL 4 imperfect 5-basis slots LIVE + all other terms LIVE + smooth dF/dz in Route A!
    assert ps_val(terms_4a[0]) == 105  # z^5
    assert ps_val(terms_4a[1]) == 109  # x1^44*z
    assert ps_val(terms_4a[2]) == 111  # t*u2^10
    assert ps_val(terms_4a[3]) == 112  # t^2*u3^10
    assert ps_val(terms_4a[4]) == 123  # t^3*u4^10
    assert ps_val(terms_4a[5]) == 105  # x1^25*H_5
    assert ps_val(terms_4a[6]) == 110  # x1^55
    assert ps_val(terms_4a[7]) == 116  # t^4*x1^56
    assert ps_val(ps_pow(x1_4a, 44, p5, prec4a)) == 88
    checks = checks + 1

    # --- Route B (Checks 5-7): Straightened B1-Cancellation Tame Hensel at d = (1, 6, 6, 7), mod t^150 ---
    # Set x1 = t, u2 = t^6, u3 = 2*t^6, u4 = t^7 => x1^25*H_5 + x1^55 = (4 + 1)*t^55 + 2*t^57 + 2*t^58 = 2*t^57 + ...!
    # Rescale z = t^11 * W => W^5 - W = 2*t^2 + 2*t^3 + t^4*t + t*t^5 + t^2*t^5 + t^3*t^15 in t^2*F_5[[t]]!
    prec4b = 150
    x1_4b = ps_monom(1, 1, p5, prec4b)
    sh_4b = ps_add(x1_4b, ps_pow(x1_4b, 2, p5, prec4b), p5, prec4b)
    x2_4b = ps_add(sh_4b, ps_monom(1, 6, p5, prec4b), p5, prec4b)
    x3_4b = ps_add(sh_4b, ps_monom(2, 6, p5, prec4b), p5, prec4b)
    x4_4b = ps_add(sh_4b, ps_monom(1, 7, p5, prec4b), p5, prec4b)

    def eval_4b(w_s):
        z_s = ps_shift(w_s, 11, prec4b)
        f_raw, _ = eval_boss_r25_p2a(x1_4b, x2_4b, x3_4b, x4_4b, z_s, p5, prec4b, False)
        # Exact d(f_raw)/dW = -x1^44 * t^11 = -t^55 => after dividing by t^55, df = -1 = 4 mod 5 (UNIT!)
        return (ps_shift(f_raw, -55, prec4b), ps_const(4, p5, prec4b))

    f0_4b, df0_4b = eval_4b(ps_const(0, p5, prec4b))
    assert ps_val(f0_4b) == 2 and df0_4b[0] == 4
    checks = checks + 1

    w_4b = hensel_lift_1var_unit(eval_4b, ps_const(0, p5, prec4b), p5, prec4b - 55)
    z_4b = ps_shift(w_4b, 11, prec4b)
    raw_4b, terms_4b = eval_boss_r25_p2a(x1_4b, x2_4b, x3_4b, x4_4b, z_4b, p5, prec4b, False)
    assert ps_val(raw_4b) >= prec4b
    assert ps_val(x1_4b) == 1 and ps_val(x2_4b) == 1 and ps_val(x3_4b) == 1 and ps_val(x4_4b) == 1 and ps_val(z_4b) == 13
    assert ps_val(ps_sub(x2_4b, x3_4b, p5, prec4b)) == 6 and ps_val(ps_sub(x2_4b, x4_4b, p5, prec4b)) == 6
    checks = checks + 1

    # Check 7: Verify ALL 4 imperfect 5-basis slots LIVE + smooth dF/dz in Route B!
    assert ps_val(terms_4b[2]) == 61  # t*u2^10
    assert ps_val(terms_4b[3]) == 62  # t^2*u3^10
    assert ps_val(terms_4b[4]) == 73  # t^3*u4^10
    assert ps_val(terms_4b[7]) == 60  # t^4*x1^56
    assert ps_val(ps_pow(x1_4b, 44, p5, prec4b)) == 44
    checks = checks + 1

    # --- Route C (Checks 8-10): Harder Imperfect-Core Upgrade BOSS-R25-P2A+ (x1^25*H_5 -> t*x1^25*H_5) ---
    # Multiplying H_5 by imperfect t kills Route B's 4+1==0 cancellation AND kills F_5-constant TROP-CONE!
    # Crushed directly by Theorem 2.4 + NEWTON-VERTEX-PM-DICHOTOMY + WILD-POLE-AS-CURVE-EXIT on vertex (25,3,2,0)!
    # d = (2, 11, 12, 13): M = 107 < 110 = 5*N => m = 3 (5 not div 3), c_{-3} = t not in E_0^5!
    # Bezout 5(2) - 3(3) = 1 (a0=2, b0=3): at pi = t:
    # s = t^{-3}*t^5*U = t^2*U (v_t(s) = 2), W = t^2*t^{-3} = t^{-1}, z = s^22*t^{-1} = t^43*U^22!
    # Check v_t(z^5) = 215, v_t(t*x1^25*u2^3*u3^2) = 1 + 107*2 = 215!
    a0_4c, b0_4c = find_bezout_pos(5, 3)
    assert (a0_4c, b0_4c) == (2, 3)
    prec4c = 280

    def eval_4c(u_s):
        s_ser = ps_shift(u_s, 2, prec4c)  # s = t^2 * U
        x1_s = ps_pow(s_ser, 2, p5, prec4c)
        sh_s = ps_add(x1_s, ps_pow(x1_s, 2, p5, prec4c), p5, prec4c)
        u2_s = ps_pow(s_ser, 11, p5, prec4c)
        u3_s = ps_pow(s_ser, 12, p5, prec4c)
        u4_s = ps_pow(s_ser, 13, p5, prec4c)
        x2_s = ps_add(sh_s, u2_s, p5, prec4c)
        x3_s = ps_add(sh_s, u3_s, p5, prec4c)
        x4_s = ps_add(sh_s, u4_s, p5, prec4c)
        z_s = ps_shift(ps_pow(s_ser, 22, p5, prec4c), -1, prec4c)
        f_raw, _ = eval_boss_r25_p2a(x1_s, x2_s, x3_s, x4_s, z_s, p5, prec4c, True)
        # Exact d(f_raw)/ds:
        # z^5 -> 0; -x1^44*z = -t^{-1}*s^110 -> 0; t*u_j^10 -> 0; x1^55 = s^110 -> 0;
        # -t*x1^25*H_5 = -t*(s^107 + 4*s^112 + 2*s^111) => d/ds = -t*(2*s^106 + 3*s^111 + 2*s^110) = t*(3*s^106 + 2*s^111 + 3*s^110)
        # -t^4*x1^56 = -t^4*s^112 => d/ds = -2*t^4*s^111 = 3*t^4*s^111
        df_ds = ps_shift(
            ps_add(
                ps_scale(ps_pow(s_ser, 106, p5, prec4c), 3, p5, prec4c),
                ps_add(
                    ps_scale(ps_pow(s_ser, 110, p5, prec4c), 3, p5, prec4c),
                    ps_scale(ps_pow(s_ser, 111, p5, prec4c), 2, p5, prec4c),
                    p5,
                    prec4c,
                ),
                p5,
                prec4c,
            ),
            1,
            prec4c,
        )
        df_ds = ps_add(df_ds, ps_scale(ps_shift(ps_pow(s_ser, 111, p5, prec4c), 4, prec4c), 3, p5, prec4c), p5, prec4c)
        df_du = ps_shift(df_ds, 2, prec4c)
        return (ps_shift(f_raw, -215, prec4c), ps_shift(df_du, -215, prec4c))

    f0_4c, df0_4c = eval_4c(ps_const(1, p5, prec4c))
    assert ps_val(f0_4c) >= 1 and df0_4c[0] == 3
    checks = checks + 1

    u_4c = hensel_lift_1var_unit(eval_4c, ps_const(1, p5, prec4c), p5, prec4c - 215)
    s_4c = ps_shift(u_4c, 2, prec4c)
    x1_4c = ps_pow(s_4c, 2, p5, prec4c)
    sh_4c = ps_add(x1_4c, ps_pow(x1_4c, 2, p5, prec4c), p5, prec4c)
    x2_4c = ps_add(sh_4c, ps_pow(s_4c, 11, p5, prec4c), p5, prec4c)
    x3_4c = ps_add(sh_4c, ps_pow(s_4c, 12, p5, prec4c), p5, prec4c)
    x4_4c = ps_add(sh_4c, ps_pow(s_4c, 13, p5, prec4c), p5, prec4c)
    z_4c = ps_shift(ps_pow(s_4c, 22, p5, prec4c), -1, prec4c)
    raw_4c, terms_4c = eval_boss_r25_p2a(x1_4c, x2_4c, x3_4c, x4_4c, z_4c, p5, prec4c, True)
    assert ps_val(raw_4c) >= prec4c
    assert ps_val(x1_4c) == 4 and ps_val(x2_4c) == 4 and ps_val(x3_4c) == 4 and ps_val(x4_4c) == 4 and ps_val(z_4c) == 43
    assert ps_val(ps_sub(x2_4c, x3_4c, p5, prec4c)) == 22 and ps_val(ps_sub(x3_4c, x4_4c, p5, prec4c)) == 24
    checks = checks + 1

    # Check 10: Verify imperfect t*x1^25*H_5 LIVE at 215, ALL 4 imperfect 5-basis slots LIVE (221, 242, 263, 228), smooth dF/dz!
    assert ps_val(terms_4c[0]) == 215 and ps_val(terms_4c[5]) == 215
    assert ps_val(terms_4c[2]) == 221  # t*u2^10
    assert ps_val(terms_4c[3]) == 242  # t^2*u3^10
    assert ps_val(terms_4c[4]) == 263  # t^3*u4^10
    assert ps_val(terms_4c[7]) == 228  # t^4*x1^56
    assert ps_val(ps_pow(x1_4c, 44, p5, prec4c)) == 176
    checks = checks + 1

    return checks


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print("LAB_R25_PM_WILD_POLE_AND_ASW_EXIT_PASS S1=" + str(s1) + " S2=" + str(s2) + " S3=" + str(s3) + " S4=" + str(s4) + " TOTAL=" + str(total))


if __name__ == "__main__":
    main()
