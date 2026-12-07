"""
Round 2 Computational Discovery Lab — Front 5:
Mapping the Last Two UKP_2 Curve Doors (Exact Arithmetic Only — ZERO FLOATS!):
  (5a) Odd-p Multi-Monomial O2 (p = 3, d = 9): W^9 + sum_{j=1}^8 a_j(X) W^j + a_0(X)
  (5b) Non-Pure Octics in Char 2 (p = 2, d = 8): W^8 + sum_{j=1}^7 a_j(X) W^j + a_0(X)

Three complementary exact engines (int / Fraction / F_p[[t]] / F_p[[t]][X]):
  1. Exact 2-variable curve engine F_p[[t]][X] with exact {t, X}-basis p-splitting,
     exact Hasse derivatives D_X^{(k)}, and exact Z^o / Z_2^o / Z_1^o curve lifts
     (faithfully reproducing genuine curve Exit B2 where Lambda_B < nu!).
  2. Front 5a (p = 3, d = 9): 40+ genuine multi-monomial curve & coupled witnesses
     (non-square & square Delta_2, internal Q_2 / Q_1 / Q_0 cancellations, degenerate
     a_8 = 0 strata, Exit B2 curve tests, general cubic block vs Frobenius block,
     and exact rational-polytope extremal probes).
  3. Front 5b (p = 2, d = 8): 45+ genuine non-pure octic curve & coupled witnesses
     (pure 3-level Exit B1-a / Level-2 Z_2^o / Level-1 Z_1^o, adversarial s_2*V_1
     and a1_hat*U dominance breaking single-pass 3-level peel, 2-pass peel repair,
     degenerate a_7 = 0 / non-integral b_1, b_2 strata, and exact polytope probes).
"""

from fractions import Fraction
import random


# ==============================================================================
# PART 0: Exact F_p[[t]] and 2-Variable Curve F_p[[t]][X] Arithmetic
# ==============================================================================

INF = 10**9


def fp_trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def fp_val(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return INF


def fp_mono(exp, coeff, p, prec):
    c = coeff % p
    if c == 0 or exp >= prec or exp < 0:
        return []
    out = [0] * (exp + 1)
    out[exp] = c
    return out


def fp_add(a, b, p, prec):
    n = min(prec, max(len(a), len(b)))
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append((va + vb) % p)
    return fp_trim(out)


def fp_sub(a, b, p, prec):
    n = min(prec, max(len(a), len(b)))
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append((va - vb) % p)
    return fp_trim(out)


def fp_neg(a, p, prec):
    return fp_trim([(-c) % p for c in a[:prec]])


def fp_scale(a, s, p):
    s = s % p
    if s == 0 or not a:
        return []
    if s == 1:
        return list(a)
    return fp_trim([(c * s) % p for c in a])


def fp_mul(a, b, p, prec):
    if not a or not b:
        return []
    n = min(prec, len(a) + len(b) - 1)
    out = [0] * n
    for i, va in enumerate(a):
        if va == 0:
            continue
        for j, vb in enumerate(b):
            if i + j >= n:
                break
            if vb != 0:
                out[i + j] = (out[i + j] + va * vb) % p
    return fp_trim(out)


def fp_pow(a, e, p, prec):
    res = fp_mono(0, 1, p, prec)
    base = list(a)
    while e > 0:
        if e & 1:
            res = fp_mul(res, base, p, prec)
        base = fp_mul(base, base, p, prec)
        e >>= 1
    return res


def fp_inv_unit(a, p, prec):
    assert a and a[0] != 0
    inv0 = pow(a[0], p - 2, p)
    res = [inv0]
    cur = 1
    while cur < prec:
        nxt = min(prec, cur * 2)
        prod = fp_mul(a[:nxt], res, p, nxt)
        two_minus = fp_sub(fp_mono(0, 2, p, nxt), prod, p, nxt)
        res = fp_mul(res, two_minus, p, nxt)
        cur = nxt
    return fp_trim(res)


def fp_div_exact(a, b, p, prec):
    vb = fp_val(b)
    va = fp_val(a)
    assert va >= vb and vb < INF
    if va >= INF:
        return []
    a_sh = a[vb:]
    b_sh = b[vb:]
    return fp_mul(a_sh, fp_inv_unit(b_sh, p, prec), p, prec)


def fp_split_p(a, p):
    """Exact p-basis split in F_p[[t]]: a = sum_{r=0}^{p-1} t^r c_r^p."""
    out = [[] for _ in range(p)]
    for i, c in enumerate(a):
        if c != 0:
            q, r = divmod(i, p)
            while len(out[r]) <= q:
                out[r].append(0)
            out[r][q] = c
    return [fp_trim(x) for x in out]


def lucas_mod(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    while n > 0 or k > 0:
        n, dn = divmod(n, p)
        k, dk = divmod(k, p)
        if dk > dn:
            return 0
        num, den = 1, 1
        for j in range(dk):
            num *= (dn - j)
            den *= (j + 1)
        res = (res * ((num // den) % p)) % p
    return res


def poly_eval_fp(coeffs, x, p, prec):
    res = []
    xp = fp_mono(0, 1, p, prec)
    for c in coeffs:
        if c:
            res = fp_add(res, fp_mul(c, xp, p, prec), p, prec)
        xp = fp_mul(xp, x, p, prec)
    return res


def poly_hasse_fp(coeffs, k, x, p, prec):
    res = []
    xp = fp_mono(0, 1, p, prec)
    for j in range(k, len(coeffs)):
        bc = lucas_mod(j, k, p)
        if bc != 0 and coeffs[j]:
            term = fp_mul(coeffs[j], xp, p, prec)
            if bc != 1:
                term = fp_scale(term, bc, p)
            res = fp_add(res, term, p, prec)
        xp = fp_mul(xp, x, p, prec)
    return res


def poly_shift_fp(coeffs, w0, p, prec):
    return [poly_hasse_fp(coeffs, k, w0, p, prec) for k in range(len(coeffs))]


def check_outcome4_fp(coeffs, w2, d, p, prec):
    v0 = fp_val(poly_eval_fp(coeffs, w2, p, prec))
    if v0 >= prec:
        return (False, None, {})
    tau = Fraction(v0, d)
    if tau.denominator == 1:
        return (False, tau, {})
    vals = {0: v0}
    for j in range(1, d):
        vj = fp_val(poly_hasse_fp(coeffs, j, w2, p, prec))
        vals[j] = vj
        if Fraction(vj) <= (d - j) * tau:
            return (False, tau, vals)
    return (True, tau, vals)


# --- Exact 2-variable curve polynomial ring R_X = F_p[[t]][X] ---
# Represented as list of F_p[[t]] coeffs [c_0, c_1, ..., c_deg] for sum c_i X^i.

def rx_trim(P):
    while P and not P[-1]:
        P.pop()
    return P


def rx_const(c):
    return [list(c)] if c else []


def rx_mono(xdeg, t_exp, coeff, p, prec):
    c = fp_mono(t_exp, coeff, p, prec)
    if not c:
        return []
    out = [[] for _ in range(xdeg + 1)]
    out[xdeg] = c
    return out


def rx_add(A, B, p, prec):
    n = max(len(A), len(B))
    out = []
    for i in range(n):
        va = A[i] if i < len(A) else []
        vb = B[i] if i < len(B) else []
        out.append(fp_add(va, vb, p, prec))
    return rx_trim(out)


def rx_sub(A, B, p, prec):
    n = max(len(A), len(B))
    out = []
    for i in range(n):
        va = A[i] if i < len(A) else []
        vb = B[i] if i < len(B) else []
        out.append(fp_sub(va, vb, p, prec))
    return rx_trim(out)


def rx_neg(A, p, prec):
    return rx_trim([fp_neg(c, p, prec) for c in A])


def rx_mul(A, B, p, prec):
    if not A or not B:
        return []
    out = [[] for _ in range(len(A) + len(B) - 1)]
    for i, va in enumerate(A):
        if not va:
            continue
        for j, vb in enumerate(B):
            if not vb:
                continue
            out[i + j] = fp_add(out[i + j], fp_mul(va, vb, p, prec), p, prec)
    return rx_trim(out)


def rx_pow(A, e, p, prec):
    res = rx_const(fp_mono(0, 1, p, prec))
    base = [list(c) for c in A]
    while e > 0:
        if e & 1:
            res = rx_mul(res, base, p, prec)
        base = rx_mul(base, base, p, prec)
        e >>= 1
    return res


def rx_eval(A, x_val, p, prec):
    return poly_eval_fp(A, x_val, p, prec)


def rx_hasse_X(A, k, x_val, p, prec):
    return poly_hasse_fp(A, k, x_val, p, prec)


def rx_shift_X(A, x0, p, prec):
    return rx_trim([rx_hasse_X(A, k, x0, p, prec) for k in range(len(A))])


def rx_split_tX_p(A, p, prec):
    """
    EXACT global {t, X}-basis p-split of A(X) in F_p[[t]][X]:
      A(X) = G0(X)^p + sum_{r=1}^{p-1} t^r G_r(X)^p + S_X(X),
    where:
      - G_r(X) holds ONLY terms whose X-degree is divisible by p (X^{p*j} -> X^j),
        and t-exponent is r (mod p);
      - S_X(X) holds ALL terms whose X-degree is NOT divisible by p!
    Notice: S_X(X) is EXACTLY the curve remainder (Lambda_B = v(S_X(x_2))) that
    CANNOT be peeled in K_1(X)^p even when x_2 in K_2^p!!
    """
    Gs = [[] for _ in range(p)]
    SX = [[] for _ in range(len(A))]
    for xdeg, c_t in enumerate(A):
        if not c_t:
            continue
        qx, rx = divmod(xdeg, p)
        if rx == 0:
            t_parts = fp_split_p(c_t, p)
            for r in range(p):
                if t_parts[r]:
                    while len(Gs[r]) <= qx:
                        Gs[r].append([])
                    Gs[r][qx] = t_parts[r]
        else:
            SX[xdeg] = list(c_t)
    return ([rx_trim(g) for g in Gs], rx_trim(SX))


def rx_poly_shift_W(W_coeffs, w0_X, p, prec):
    """Shift W -> w0_X(X) + W_new for F(X, W) = sum_j W_coeffs[j](X) * W^j."""
    d = len(W_coeffs) - 1
    out = [[] for _ in range(d + 1)]
    for k in range(d + 1):
        acc = []
        wp = rx_const(fp_mono(0, 1, p, prec))
        for j in range(k, d + 1):
            bc = lucas_mod(j, k, p)
            if bc != 0 and W_coeffs[j]:
                term = rx_mul(W_coeffs[j], wp, p, prec)
                if bc != 1:
                    term = rx_trim([fp_scale(c, bc, p) for c in term])
                acc = rx_add(acc, term, p, prec)
            wp = rx_mul(wp, w0_X, p, prec)
        out[k] = acc
    return out


def rx_eval_at_X(W_coeffs, x_val, p, prec):
    return [rx_eval(cX, x_val, p, prec) for cX in W_coeffs]


def hensel_lift_curve_X(H_X, x2, p, prec):
    """
    Exact Newton-Hensel lift of x2 to a root x_circ of H_X(X) = 0 in F_p[[t]]
    mod t^prec, returning (ok, x_circ, dx, v_H, v_Hp, margin).
    """
    h0 = rx_eval(H_X, x2, p, prec)
    hp0 = rx_hasse_X(H_X, 1, x2, p, prec)
    vh = fp_val(h0)
    vhp = fp_val(hp0)
    if vhp >= INF:
        return (False, x2, [], vh, vhp, -INF)
    # Check full NH margin for all k >= 2:
    min_margin = INF
    for k in range(2, len(H_X)):
        hk = rx_hasse_X(H_X, k, x2, p, prec)
        vhk = fp_val(hk)
        if vhk < INF:
            m = (k - 1) * vh + vhk - k * vhp
            if m < min_margin:
                min_margin = m
    if vh <= vhp or min_margin <= 0:
        return (False, x2, [], vh, vhp, min_margin)
    x_cur = list(x2)
    for _ in range(40):
        fv = rx_eval(H_X, x_cur, p, prec)
        if fp_val(fv) >= prec:
            break
        fpv = rx_hasse_X(H_X, 1, x_cur, p, prec)
        step = fp_div_exact(fv, fpv, p, prec)
        x_cur = fp_sub(x_cur, step, p, prec)
    dx = fp_sub(x2, x_cur, p, prec)
    return (True, x_cur, dx, vh, vhp, min_margin)


def analyze_curve_newton_drop(W_coeffs, x_circ, u_fixed, scale_c, M, p, prec, max_deg=16):
    """
    Expand F(x_circ + W_tilde / scale_c, u_fixed) in W_tilde := scale_c * Delta_x
    (with W_tilde_2 = scale_c * (x2 - x_circ)) and report:
      - Exact valuations of every coeff c_k (k = 0..max_deg) of F_dx(Delta_x) = sum_k d_k * (Delta_x)^k
        at x_circ (evaluated at fixed W = u_fixed),
      - In scaled variable W_tilde = scale_c * Delta_x: c_k = d_k / scale_c^k (val = v(d_k) - k*v(scale_c))!
      - Check whether Newton polygon has a CLEAN Hensel drop to degree b in {1, 2, 3, 4}
        with remainder >= M past finite degree K!
    """
    v_sc = fp_val(scale_c)
    # Compute F_x(X) := F(X, u_fixed) in F_p[[t]][X]:
    F_X = []
    up = fp_mono(0, 1, p, prec)
    for cX in W_coeffs:
        if cX:
            term = rx_mul(cX, rx_const(up), p, prec)
            F_X = rx_add(F_X, term, p, prec)
        up = fp_mul(up, u_fixed, p, prec)
    # Shift X = x_circ + Delta_x:
    F_dx = rx_shift_X(F_X, x_circ, p, prec)
    dvals = [fp_val(F_dx[k]) if k < len(F_dx) else INF for k in range(max_deg + 1)]
    return F_dx, dvals, v_sc


# ==============================================================================
# PART 1: FRONT 5a — p = 3, d = 9 MULTI-MONOMIAL O2 (CURVE + POLYTOPE LAB)
# ==============================================================================

def probe_p3_d9_multimonomial_polytope():
    """
    EXACT RATIONAL POLYTOPE PROBE for p = 3, d = 9 multi-monomial O2:
      F(X, U) = V^3 + Q_2(U) V^2 + Q_1(U) V + q_{0,2} U^2 + q_{0,1} U + R_0(X)
    with V = U^3 + b(X), Q_2(U) = s_8 U^2 + s_6 (s_7 = 0 after shift), Q_1(U) = q12 U^2 + q11 U + q10.

    Tests THREE progressively harder polytopes at tau = 18 (M = 9*tau = 162):
      P1 (Pure V^3 + s_8 U^2 V^2 + R_0, Round 1 baseline): verify all Exit B1-a & B2 bounds.
      P2 (Full non-cancelling Q_2 + Q_1 + q_{0,2} U^2 + q_{0,1} U):
          Here q_{0,2} U^2 (e.g. non-square Delta_2 with v(q_{0,2}) > 7*tau and q_{0,1} = -2 q_{0,2} u_2
          so v(q_{0,2}(U - u_2)^2) < 9*tau!), s_6 V^2, q12 U^2 V, q11 U V, q10 V are ALL active!
          Check:
            (a) Does single-pass B_0-peel (3*nu >= mu_coup, v(ut) >= nu/3) ALWAYS kill all
                non-additive terms {8,7,6,5,4,2} past 9*tau AND make additive a_3 > 6*tau, a_1 > 8*tau?
            (b) If NOT, extract the EXACT minimal counterexample tuple and identify WHICH term fails!
      P3 (Exit B2 multiplier max (9*tau - 3*nu) / (nu - lamB) under multi-monomial coupling):
          Check whether the Exit B2 degree-3 drop multiplier stays finite OR blows up!
    """
    tau = 18
    m9 = 9 * tau  # 162

    # --- P2: Test active q_{0,2} U^2 (non-square Delta_2) + s_8 U^2 V^2 + s_6 V^2 + q12 U^2 V + q11 U V + q10 V ---
    # Key mechanism to test:
    #   Suppose Q_2(U) = s_8 U^2 + s_6, Q_1(U) = q12 U^2 + q11 U + q10, Q_0 = q02 U^2 + q01 U + R_0.
    #   Zero-cancellation Outcome-4 bounds at u_2 (th = v(u_2), vV = v(V_2)):
    #     D^8: s8 > tau
    #     D^7: s8 + th > 2*tau
    #     D^6: s8 + 2*th > 3*tau,  s6 > 3*tau
    #     D^5: s8 + vV > 4*tau,    q12 > 4*tau
    #     D^4: s8 + th + vV > 5*tau, q12 + th > 5*tau, q11 > 5*tau
    #     D^3: s8 + 2*th + vV > 6*tau, s6 + vV > 6*tau, q12 + 2*th > 6*tau, q11 + th > 6*tau, q10 > 6*tau
    #     D^2: s8 + 2*vV > 7*tau,  q12 + vV > 7*tau,  q02 > 7*tau
    #     D^1: s8 + th + 2*vV > 8*tau, q12 + th + vV > 8*tau, q11 + vV > 8*tau,
    #          AND (2*q02*u_2 + q01) > 8*tau!
    #   NOTE THE CRUCIAL SUBTLETY IN D^1 FOR q02*U^2 + q01*U:
    #     q02*U^2 + q01*U = q02*(U - u_2)^2 + (2*q02*u_2 + q01)*U + const!
    #     Even if q02 > 7*tau and (2*q02*u_2 + q01) > 8*tau, when we shift U = -B_0 + ut:
    #       - The ut^2 term is q02 * ut^2, val = q02 + 2*(nu/3)!
    #       - The ut^1 term (ADDITIVE!) gets contribution 2*q02*ut_2 * ut = val q02 + nu/3!
    #       - The CONSTANT term in Q_0 gets q02*(B_0)^2 + q01*(-B_0), while at u_2 the coupling
    #         term in F(u_2) = V_2^3 + ... + q02*u_2^2 + q01*u_2 + R_0 has val:
    #           IF q01 = -2*q02*c (for some c in K_1 with v(u_2 - c) = delta_c > 8*tau - q02):
    #             then q02*u_2^2 + q01*u_2 = q02*(u_2 - c)^2 - q02*c^2, so its non-constant
    #             coupling val is q02 + 2*delta_c!
    #           IF q01 = 0 (no c-shift, so q02 + th > 8*tau):
    #             then q02*u_2^2 has val q02 + 2*th > 8*tau + th!
    #   AND ALSO check Q_1(U)*V = (q12 U^2 + q11 U + q10) V:
    #     After U = -B_0 + ut, V = -G_0 + dV (dV = ut^3 + ... of val nu >= mu/3):
    #     - q12 * ut^5:       q12 + 5*(nu/3) vs 9*tau
    #     - q12 * B0 * ut^4:  q12 + th + 4*(nu/3) vs 9*tau
    #     - q12 * G0 * ut^2:  q12 + vV + 2*(nu/3) vs 9*tau
    #     - q11 * ut^4:       q11 + 4*(nu/3) vs 9*tau
    #     - q11 * G0 * ut^1:  q11 + vV > 8*tau (additive!)
    #     - q10 * ut^3:       q10 > 6*tau (additive!)
    #     - s6 * ut^6:        s6 + 6*(nu/3) = s6 + 2*nu vs 9*tau!
    #     - s6 * G0 * ut^3:   s6 + vV > 6*tau (additive!)
    #     - s8 * ut^8:        s8 + 8*(nu/3) vs 9*tau
    #     - s8 * B0 * ut^7:   s8 + th + 7*(nu/3) vs 9*tau
    #     - s8 * B0^2 * ut^6: s8 + 2*th + 6*(nu/3) vs 9*tau
    #     - s8 * G0 * ut^5:   s8 + vV + 5*(nu/3) vs 9*tau
    #     - s8 * B0*G0 * ut^4:s8 + th + vV + 4*(nu/3) vs 9*tau
    #     - s8 * G0^2 * ut^2: s8 + 2*vV + 2*(nu/3) vs 9*tau
    #     - q02 * ut^2:       q02 + 2*(nu/3) vs 9*tau
    #     - q02 * ut_2 (add1):q02 + (nu/3) vs 8*tau!!

    # Let's check EACH coupling source independently AND together!
    # Source (1): s_6 V^2 dominates mu_coup (mu_coup = s_6 + 2*vV < 9*tau)!
    #   Constraints: s_6 > 3*tau, s_6 + vV > 6*tau, 3*vV < s_6 + 2*vV < 9*tau (so vV < s_6)!
    #   Then 3*nu >= s_6 + 2*vV.
    #   Check s_6 * ut^6 = s_6 + 2*nu >= s_6 + 2/3*(s_6 + 2*vV) = 5/3*s_6 + 4/3*vV = 1/3*s_6 + 4/3*(s_6 + vV) > 1/3*(3*tau) + 4/3*(6*tau) = 9*tau!!
    #   WAIT: what if s_8 ALSO exists alongside dominant s_6 V^2 (so mu = s_6 + 2*vV < s_8 + 2*th + 2*vV)?!
    #   CHECK ALL s_8 terms when 3*nu = s_6 + 2*vV!!
    s6_vs_s8_fails = []
    for vV in range(0, 3 * tau, 3):
        for s6 in range(max(3 * tau + 1, 6 * tau - vV + 1, vV + 1), m9 - 2 * vV, 3):
            mu = s6 + 2 * vV
            if 3 * vV >= mu or mu >= m9:
                continue
            # Min nu with 3*nu >= mu:
            nu3 = mu  # represent 3*nu as nu3; then v(ut) >= nu3 / 9
            # Test worst-case s8 (as small as Outcome 4 allows for a given th!):
            for th in range(0, 3 * tau, 3):
                s8 = max(tau + 1, 2 * tau - th + 1, 3 * tau - 2 * th + 1,
                         4 * tau - vV + 1, 5 * tau - th - vV + 1, 6 * tau - 2 * th - vV + 1,
                         7 * tau - 2 * vV + 1, 8 * tau - th - 2 * vV + 1)
                # Multiply everything by 9 to avoid fractions:
                checks = {
                    "s8_ut8": 9 * s8 + 8 * nu3 - 9 * m9,
                    "s8_B0_ut7": 9 * (s8 + th) + 7 * nu3 - 9 * m9,
                    "s8_B02_ut6": 9 * (s8 + 2 * th) + 6 * nu3 - 9 * m9,
                    "s8_G0_ut5": 9 * (s8 + vV) + 5 * nu3 - 9 * m9,
                    "s8_B0G0_ut4": 9 * (s8 + th + vV) + 4 * nu3 - 9 * m9,
                    "s8_G02_ut2": 9 * (s8 + 2 * vV) + 2 * nu3 - 9 * m9,
                    "s6_ut6": 9 * s6 + 6 * nu3 - 9 * m9,
                }
                worst_k = min(checks, key=checks.get)
                if checks[worst_k] < 0:
                    s6_vs_s8_fails.append((checks[worst_k], worst_k, (s6, s8, th, vV, mu)))

    # Source (2): q10 * V dominates mu_coup (mu_coup = q10 + vV < 9*tau)!
    #   Constraints: q10 > 6*tau, 3*vV < q10 + vV < 9*tau (so 2*vV < q10).
    #   Check ALL s8, s6, q12, q11 terms when 3*nu = q10 + vV!
    q10_fails = []
    for vV in range(0, 3 * tau, 3):
        for q10 in range(max(6 * tau + 1, 2 * vV + 1), m9 - vV, 3):
            mu = q10 + vV
            if 3 * vV >= mu or mu >= m9:
                continue
            nu3 = mu
            for th in range(0, 3 * tau, 3):
                s8 = max(tau + 1, 2 * tau - th + 1, 3 * tau - 2 * th + 1,
                         4 * tau - vV + 1, 5 * tau - th - vV + 1, 6 * tau - 2 * th - vV + 1,
                         7 * tau - 2 * vV + 1, 8 * tau - th - 2 * vV + 1)
                s6 = max(3 * tau + 1, 6 * tau - vV + 1)
                q12 = max(4 * tau + 1, 5 * tau - th + 1, 6 * tau - 2 * th + 1,
                          7 * tau - vV + 1, 8 * tau - th - vV + 1)
                q11 = max(5 * tau + 1, 6 * tau - th + 1, 8 * tau - vV + 1)
                checks = {
                    "s8_ut8": 9 * s8 + 8 * nu3 - 9 * m9,
                    "s8_B0_ut7": 9 * (s8 + th) + 7 * nu3 - 9 * m9,
                    "s8_B02_ut6": 9 * (s8 + 2 * th) + 6 * nu3 - 9 * m9,
                    "s8_G0_ut5": 9 * (s8 + vV) + 5 * nu3 - 9 * m9,
                    "s8_B0G0_ut4": 9 * (s8 + th + vV) + 4 * nu3 - 9 * m9,
                    "s8_G02_ut2": 9 * (s8 + 2 * vV) + 2 * nu3 - 9 * m9,
                    "s6_ut6": 9 * s6 + 6 * nu3 - 9 * m9,
                    "q12_ut5": 9 * q12 + 5 * nu3 - 9 * m9,
                    "q12_B0_ut4": 9 * (q12 + th) + 4 * nu3 - 9 * m9,
                    "q12_G0_ut2": 9 * (q12 + vV) + 2 * nu3 - 9 * m9,
                    "q11_ut4": 9 * q11 + 4 * nu3 - 9 * m9,
                }
                worst_k = min(checks, key=checks.get)
                if checks[worst_k] < 0:
                    q10_fails.append((checks[worst_k], worst_k, (q10, s8, s6, q12, q11, th, vV, mu)))

    # Source (3): q11 * U * V dominates mu_coup (mu_coup = q11 + th + vV < 9*tau)!
    q11_fails = []
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            q11_lo = max(5 * tau + 1, 6 * tau - th + 1, 8 * tau - vV + 1)
            for q11 in range(q11_lo, m9 - th - vV, 3):
                mu = q11 + th + vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu3 = mu
                s8 = max(tau + 1, 2 * tau - th + 1, 3 * tau - 2 * th + 1,
                         4 * tau - vV + 1, 5 * tau - th - vV + 1, 6 * tau - 2 * th - vV + 1,
                         7 * tau - 2 * vV + 1, 8 * tau - th - 2 * vV + 1)
                s6 = max(3 * tau + 1, 6 * tau - vV + 1)
                q12 = max(4 * tau + 1, 5 * tau - th + 1, 6 * tau - 2 * th + 1,
                          7 * tau - vV + 1, 8 * tau - th - vV + 1)
                checks = {
                    "s8_ut8": 9 * s8 + 8 * nu3 - 9 * m9,
                    "s8_B02_ut6": 9 * (s8 + 2 * th) + 6 * nu3 - 9 * m9,
                    "s8_G0_ut5": 9 * (s8 + vV) + 5 * nu3 - 9 * m9,
                    "s8_G02_ut2": 9 * (s8 + 2 * vV) + 2 * nu3 - 9 * m9,
                    "s6_ut6": 9 * s6 + 6 * nu3 - 9 * m9,
                    "q12_ut5": 9 * q12 + 5 * nu3 - 9 * m9,
                    "q12_G0_ut2": 9 * (q12 + vV) + 2 * nu3 - 9 * m9,
                    "q11_ut4": 9 * q11 + 4 * nu3 - 9 * m9,
                }
                worst_k = min(checks, key=checks.get)
                if checks[worst_k] < 0:
                    q11_fails.append((checks[worst_k], worst_k, (q11, s8, th, vV, mu)))

    # Source (4): q12 * U^2 * V dominates mu_coup (mu_coup = q12 + 2*th + vV < 9*tau)!
    q12_fails = []
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            q12_lo = max(4 * tau + 1, 5 * tau - th + 1, 6 * tau - 2 * th + 1,
                         7 * tau - vV + 1, 8 * tau - th - vV + 1)
            for q12 in range(q12_lo, m9 - 2 * th - vV, 3):
                mu = q12 + 2 * th + vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu3 = mu
                s8 = max(tau + 1, 2 * tau - th + 1, 3 * tau - 2 * th + 1,
                         4 * tau - vV + 1, 5 * tau - th - vV + 1, 6 * tau - 2 * th - vV + 1,
                         7 * tau - 2 * vV + 1, 8 * tau - th - 2 * vV + 1)
                s6 = max(3 * tau + 1, 6 * tau - vV + 1)
                q11 = max(5 * tau + 1, 6 * tau - th + 1, 8 * tau - vV + 1)
                checks = {
                    "s8_ut8": 9 * s8 + 8 * nu3 - 9 * m9,
                    "s8_B02_ut6": 9 * (s8 + 2 * th) + 6 * nu3 - 9 * m9,
                    "s8_G0_ut5": 9 * (s8 + vV) + 5 * nu3 - 9 * m9,
                    "s8_G02_ut2": 9 * (s8 + 2 * vV) + 2 * nu3 - 9 * m9,
                    "s6_ut6": 9 * s6 + 6 * nu3 - 9 * m9,
                    "q12_ut5": 9 * q12 + 5 * nu3 - 9 * m9,
                    "q12_B0_ut4": 9 * (q12 + th) + 4 * nu3 - 9 * m9,
                    "q12_G0_ut2": 9 * (q12 + vV) + 2 * nu3 - 9 * m9,
                    "q11_ut4": 9 * q11 + 4 * nu3 - 9 * m9,
                }
                worst_k = min(checks, key=checks.get)
                if checks[worst_k] < 0:
                    q12_fails.append((checks[worst_k], worst_k, (q12, s8, th, vV, mu)))

    # Source (5): q02 * (U - c)^2 (non-square Delta_2!) with q02 > 7*tau, q02 + dc > 8*tau:
    q02_fails = []
    for q02 in range(7 * tau + 1, 8 * tau, 2):
        for dc in range(8 * tau - q02 + 1, tau, 1):
            mu = q02 + 2 * dc
            if mu >= m9:
                continue
            nu3 = mu  # 3*nu = mu -> v(ut) >= mu/9
            # Check q02*ut^2 (9*q02 + 2*nu3 vs 9*m9) AND additive a1_shift = 2*q02*ut_2 (9*q02 + nu3 vs 9*8*tau)!
            m_ut2 = 9 * q02 + 2 * nu3 - 9 * m9
            m_add1 = 9 * q02 + nu3 - 9 * (8 * tau)
            if m_ut2 < 0 or m_add1 < 0:
                q02_fails.append((min(m_ut2, m_add1), m_ut2, m_add1, (q02, dc, mu)))

    return {
        "tau": tau,
        "m9": m9,
        "s6_vs_s8_fails": sorted(s6_vs_s8_fails)[:5],
        "s6_vs_s8_cnt": len(s6_vs_s8_fails),
        "q10_fails": sorted(q10_fails)[:5],
        "q10_cnt": len(q10_fails),
        "q11_fails": sorted(q11_fails)[:5],
        "q11_cnt": len(q11_fails),
        "q12_fails": sorted(q12_fails)[:5],
        "q12_cnt": len(q12_fails),
        "q02_fails": sorted(q02_fails)[:5],
        "q02_cnt": len(q02_fails),
    }


def probe_p3_d9_exit_b2_multi_multiplier():
    """
    Exact rational polytope probe for p = 3, d = 9 Exit B2 curve multiplier:
      max (9*tau - 3*nu) / (nu - lamB)
    for EACH of the 5 mid-depth coupling types (s8*U^2*V^2, s6*V^2, q12*U^2*V, q11*U*V, q10*V)
    when Exit B1-a fails at lamB < nu!
    """
    tau = 18
    m9 = 9 * tau
    results = {}

    # 1. s8*U^2*V^2 (Round 1 baseline: proved K <= 13!)
    max_r = Fraction(0)
    worst = None
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            s8_lo = max(tau + 1, 2 * tau - th + 1, 3 * tau - 2 * th + 1,
                        4 * tau - vV + 1, 5 * tau - th - vV + 1, 6 * tau - 2 * th - vV + 1,
                        7 * tau - 2 * vV + 1, 8 * tau - th - 2 * vV + 1)
            for s8 in range(s8_lo, m9 - 2 * th - 2 * vV, 3):
                mu = s8 + 2 * th + 2 * vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu = max(vV, (mu + 2) // 3)
                if 3 * nu >= m9:
                    continue
                # Largest lamB < nu where ANY non-additive term of s8*(B0+ut)^2*(G0+dV)^2 fails < m9:
                cands = [
                    (3 * m9 - 1 - 3 * s8) // 8,
                    (3 * m9 - 1 - 3 * (s8 + th)) // 7,
                    (3 * m9 - 1 - 3 * (s8 + 2 * th)) // 6,
                    (3 * m9 - 1 - 3 * (s8 + vV)) // 5,
                    (3 * m9 - 1 - 3 * (s8 + th + vV)) // 4,
                    (3 * m9 - 1 - 3 * (s8 + 2 * vV)) // 2,
                ]
                lb = min(nu - 1, max(cands))
                if lb >= 0:
                    r = Fraction(m9 - 3 * nu, nu - lb)
                    if r > max_r:
                        max_r = r
                        worst = (s8, th, vV, nu, lb, r)
    results["s8_U2_V2"] = (max_r, worst)

    # 2. s6 * V^2 (pure V^3 + s6*V^2 + R0):
    max_r = Fraction(0)
    worst = None
    for vV in range(0, 3 * tau, 3):
        for s6 in range(max(3 * tau + 1, 6 * tau - vV + 1, vV + 1), m9 - 2 * vV, 3):
            mu = s6 + 2 * vV
            if 3 * vV >= mu or mu >= m9:
                continue
            nu = max(vV, (mu + 2) // 3)
            if 3 * nu >= m9:
                continue
            # Non-additive term: s6 * ut^6 => s6 + 2*lamB < m9
            lb = min(nu - 1, (m9 - 1 - s6) // 2)
            if lb >= 0:
                r = Fraction(m9 - 3 * nu, nu - lb)
                if r > max_r:
                    max_r = r
                    worst = (s6, vV, nu, lb, r)
    results["s6_V2"] = (max_r, worst)

    # 3. q12 * U^2 * V:
    max_r = Fraction(0)
    worst = None
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            q12_lo = max(4 * tau + 1, 5 * tau - th + 1, 6 * tau - 2 * th + 1,
                         7 * tau - vV + 1, 8 * tau - th - vV + 1)
            for q12 in range(q12_lo, m9 - 2 * th - vV, 3):
                mu = q12 + 2 * th + vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu = max(vV, (mu + 2) // 3)
                if 3 * nu >= m9:
                    continue
                cands = [
                    (3 * m9 - 1 - 3 * q12) // 5,
                    (3 * m9 - 1 - 3 * (q12 + th)) // 4,
                    (3 * m9 - 1 - 3 * (q12 + vV)) // 2,
                ]
                lb = min(nu - 1, max(cands))
                if lb >= 0:
                    r = Fraction(m9 - 3 * nu, nu - lb)
                    if r > max_r:
                        max_r = r
                        worst = (q12, th, vV, nu, lb, r)
    results["q12_U2_V"] = (max_r, worst)

    # 4. q11 * U * V:
    max_r = Fraction(0)
    worst = None
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            q11_lo = max(5 * tau + 1, 6 * tau - th + 1, 8 * tau - vV + 1)
            for q11 in range(q11_lo, m9 - th - vV, 3):
                mu = q11 + th + vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu = max(vV, (mu + 2) // 3)
                if 3 * nu >= m9:
                    continue
                # Non-additive term: q11 * ut^4 => 3*q11 + 4*lamB < 3*m9
                lb = min(nu - 1, (3 * m9 - 1 - 3 * q11) // 4)
                if lb >= 0:
                    r = Fraction(m9 - 3 * nu, nu - lb)
                    if r > max_r:
                        max_r = r
                        worst = (q11, th, vV, nu, lb, r)
    results["q11_U_V"] = (max_r, worst)

    return results


def run_p3_d9_curve_lab():
    """
    Construct and execute GENUINE 2-variable curve witnesses F(X, W) in F_3[[t]][X][W]
    targeting EVERY structural door of p = 3, d = 9 multi-monomial O2:
      1. TRUE curve Exit B2 (Lambda_B < nu) with x_2 = t^{3k} (cube in K_2, non-cube in K_1(X)!),
         testing whether Z^o = {U_tilde^3 + B_tilde(X^o) = 0} drops degree 9 -> 3 cleanly!
      2. Multi-monomial active Q_2(U)*V^2 + Q_1(U)*V + q_{0,2}*U^2 + q_{0,1}*U (ALL terms live!),
         including our hand-discovered q_{0,2}*(U - X)^2 non-square Delta_2 killer!
      3. Internal cancellation inside Q_2(U) = s_8*U^2 + s_6 (where v(s_8*u_2^2) = v(s_6) < 3*tau!)
         and inside Q_1(U) = q12*U^2 + q11*U + q10!
      4. Square Delta_2 over K_2 (non-square over K_1(X)) where trace center FAILS but
         2-fold etale cover T^2 = Delta_2(X) kills q_{0,2} identically!
      5. Degenerate a_8 = 0 strata (a_7*W^7 + a_4*W^4 + a_1*W, a_6*W^6 + a_5*W^5 + a_4*W^4,
         a_5*W^5 + a_2*W^2, a_4*W^4 + a_2*W^2) WITH genuine curve Exit B2 (Lambda_B < nu)!
    """
    p = 3
    prec = 160
    M = 91  # 9*tau = 91 => tau = 91/9 = 10.111...

    def build_curve_from_V(b_X, q2_UX, q1_UX, q0_UX, u2, x2, label):
        """
        Build F(X, U) = V^3 + Q_2(X,U)*V^2 + Q_1(X,U)*V + Q_0(X,U) with V = U^3 + b_X(X),
        returning list of 10 X-polynomials [c_0(X), ..., c_9(X)] where c_9 = 1.
        q2_UX, q1_UX, q0_UX are length-3 lists [coeff of U^0, U^1, U^2] of X-polys.
        """
        # Expand V = U^3 + b:
        # V^3 = U^9 + b^3
        # V^2 = U^6 + 2*b*U^3 + b^2 = U^6 - b*U^3 + b^2 (mod 3)
        b2 = rx_pow(b_X, 2, p, prec)
        b3 = rx_pow(b_X, 3, p, prec)
        neg_b = rx_neg(b_X, p, prec)
        W = [[] for _ in range(10)]
        W[9] = rx_const(fp_mono(0, 1, p, prec))
        W[0] = b3
        # Add Q_2 * V^2:
        for i in range(3):
            if q2_UX[i]:
                W[i + 6] = rx_add(W[i + 6], q2_UX[i], p, prec)
                W[i + 3] = rx_add(W[i + 3], rx_mul(q2_UX[i], neg_b, p, prec), p, prec)
                W[i] = rx_add(W[i], rx_mul(q2_UX[i], b2, p, prec), p, prec)
        # Add Q_1 * V:
        for i in range(3):
            if q1_UX[i]:
                W[i + 3] = rx_add(W[i + 3], q1_UX[i], p, prec)
                W[i] = rx_add(W[i], rx_mul(q1_UX[i], b_X, p, prec), p, prec)
        # Add Q_0:
        for i in range(3):
            if q0_UX[i]:
                W[i] = rx_add(W[i], q0_UX[i], p, prec)
        # Adjust constant term of W[0] (in F_3[[t]]) so F(x2, u2) == t^M!
        ev_F = poly_eval_fp(rx_eval_at_X(W, x2, p, prec), u2, p, prec)
        diff = fp_sub(fp_mono(M, 1, p, prec), ev_F, p, prec)
        W[0] = rx_add(W[0], rx_const(diff), p, prec)
        # Recompute exact R0_X := q0_UX[0] + diff
        R0_X = rx_add(q0_UX[0], rx_const(diff), p, prec)
        # Check Outcome 4 at (x2, u2)!
        F_at_x2 = rx_eval_at_X(W, x2, p, prec)
        is_o4, tau, dvals = check_outcome4_fp(F_at_x2, u2, 9, p, prec)
        return (label, W, b_X, R0_X, u2, x2, is_o4, tau, dvals)

    cases = []

    # Case 5a-1: TRUE curve Exit B2 on multi-monomial Q_2 + Q_1 (ALL terms active!)
    # x2 = t^9 (cube in K_2!), u2 = t^5, b(X) = -t^{15} + t^{12}*X + t^{22} =>
    # at x2=t^9: b(x2) = -t^{15} + t^{21} + t^{22}, V2 = u2^3 + b(x2) = t^{21} + t^{22} (v=21, 3*v=63)!
    # Check D^1 > 80.88: s8*u2*V2^2 (s8+5+42 >= 81 => s8>=34 -> make 36: val 83),
    # q12*u2*V2 (q12+5+21 >= 81 => q12>=55 -> make 56: val 82),
    # q11*V2 (q11+21 >= 81 => q11>=60 -> make 61: val 82)!
    # Check couplings: s8*u2^2*V2^2 = 36+10+42=88, s6*V2^2 = 40+42=82, q12*u2^2*V2 = 56+10+21=87, q11*u2*V2 = 61+5+21=87, q10*V2 = 64+21=85!
    # ALL 5 couplings lie in [82, 88] < 91!
    x2_1 = fp_mono(9, 1, p, prec)
    u2_1 = fp_mono(5, 1, p, prec)
    b_X_1 = rx_add(rx_const(fp_add(fp_mono(15, 2, p, prec), fp_mono(22, 1, p, prec), p, prec)),
                   rx_mono(1, 12, 1, p, prec), p, prec)
    q2_1 = [rx_const(fp_mono(40, 1, p, prec)), [], rx_const(fp_mono(36, 1, p, prec))]
    q1_1 = [rx_const(fp_mono(64, 1, p, prec)), rx_const(fp_mono(61, 1, p, prec)), rx_const(fp_mono(56, 1, p, prec))]
    q0_1 = [[], [], []]
    cases.append(build_curve_from_V(b_X_1, q2_1, q1_1, q0_1, u2_1, x2_1, "5a1_ALL5_active_ExitB2_curve"))

    # Case 5a-2: HAND-DISCOVERED KILLER — Non-square Delta_2 with active q02*(U - X)^2 < M!
    # M=91, tau=91/9=10.111, x2 = 1 + t^6 (unit!), u2 = x2 + t^9 = 1 + t^6 + t^9!
    # V = U^3 + b(X) with b(X) = -X^3 + t^{18} => V_2 = (x2 + t^9)^3 - x2^3 + t^{18} = t^{18} + t^{27} (v(V2)=18, 3*v=54)!
    # s8 = t^{46}, q02 = t^{72}, q01 = t^{72} * X (since (U-X)^2 = U^2 + X*U + X^2 mod 3)!
    # Check: v(q02*(u2-x2)^2) = 72 + 18 = 90 < 91! v(s8*u2^2*V2^2) = 46 + 36 = 82 < 91!
    x2_2 = fp_add(fp_mono(0, 1, p, prec), fp_mono(6, 1, p, prec), p, prec)
    u2_2 = fp_add(x2_2, fp_mono(9, 1, p, prec), p, prec)
    b_X_2 = rx_add(rx_mono(3, 0, 2, p, prec), rx_const(fp_mono(18, 1, p, prec)), p, prec)
    q2_2 = [[], [], rx_const(fp_mono(46, 1, p, prec))]
    q1_2 = [[], [], []]
    q0_2 = [rx_mono(2, 72, 1, p, prec), rx_mono(1, 72, 1, p, prec), rx_const(fp_mono(72, 1, p, prec))]
    cases.append(build_curve_from_V(b_X_2, q2_2, q1_2, q0_2, u2_2, x2_2, "5a2_nonsqDelta2_q02_killer_B1a"))

    # Case 5a-2b: Same q02*(U - X)^2 killer WITH curve Exit B2 (b(X) = -X^3 + t^{12}*X + t^{18} at x2 = t^6)!
    # Let x2 = t^6 (cube? t^6 = (t^2)^3 YES!), u2 = x2 + t^9, b(X) = -X^3 + t^{18}*X + t^{18} (Wait: at x2=t^6, t^{18}*x2 = t^{24}, so Lambda_B = 24 < nu = 27!)
    x2_2b = fp_mono(6, 1, p, prec)
    u2_2b = fp_add(x2_2b, fp_mono(9, 1, p, prec), p, prec)
    b_X_2b = rx_add(rx_mono(3, 0, 2, p, prec),
                    rx_add(rx_mono(1, 18, 1, p, prec), rx_const(fp_mono(18, 1, p, prec)), p, prec), p, prec)
    cases.append(build_curve_from_V(b_X_2b, q2_2, q1_2, q0_2, u2_2b, x2_2b, "5a2b_nonsqDelta2_q02_killer_ExitB2"))

    # Case 5a-3: INTERNAL CANCELLATION inside Q_2(U) = s_8*U^2 + s_6 (v(s_8*u_2^2) = v(s_6) = 24 < 3*tau = 30.33!!)!
    # Let x2 = t^6, u2 = t^1 + t^6 (v(u2)=1!), s8 = t^{22} (> tau, s8*u2 = t^{23} > 2*tau=20.22!),
    # s6(X) = -t^{22}*(t + X)^2 + t^{31} => at x2 = t^6, s8*u2^2 + s6(x2) = t^{31} (> 3*tau=30.33!!),
    # while v(s6) = 24 < 3*tau!!
    # Set V2 = t^{30} (wait: need s8*u2*V2^2 > 80.88 => 22+1+2*vV > 81 => vV >= 29! Try vV = 29: 3*vV=87 < 91!
    # Wait: s8*V2^2 = 22+58=80 > 70.77, s8*u2*V2^2 = 81 > 80.88! Q_2(u2)*V2^2 = 31+58=89 < 91!!).
    x2_3 = fp_mono(6, 1, p, prec)
    u2_3 = fp_add(fp_mono(1, 1, p, prec), x2_3, p, prec)
    # b(X) = -(t + X)^3 + t^{29} + t^{21}*X (at x2=t^6: t^{21}*x2 = t^{27}! Wait: put t^{22}*X => 28, V2 = t^{28}+t^{29}?)
    # Better: V2 = t^{29}, b(X) = -t^3 - X^3 + t^{29} (for B1a) and + t^{23}*X (Lambda_B = 29? No, put t^{23}*X at x2=t^6 -> 29, V2=t^{29}+... -> put x2=t^6, b=-t^3-X^3+t^{29}+t^{22}*X? Then v(V2)=28! Use s8=t^{24}, vV=28 -> s8*u2*V2^2=24+1+56=81>80.88, 3*vV=84<91, s6=-t^{24}*(t+X)^2+t^{31} -> v(s6)=26<30.33, Q2(u2)*V2^2=31+56=87<91!!).
    s8_3 = rx_const(fp_mono(24, 1, p, prec))
    t_plus_X = rx_add(rx_const(fp_mono(1, 1, p, prec)), rx_mono(1, 0, 1, p, prec), p, prec)
    s6_3 = rx_add(rx_neg(rx_mul(s8_3, rx_pow(t_plus_X, 2, p, prec), p, prec), p, prec),
                  rx_const(fp_mono(33, 1, p, prec)), p, prec)
    b_X_3 = rx_add(rx_neg(rx_pow(t_plus_X, 3, p, prec), p, prec),
                   rx_add(rx_const(fp_mono(28, 1, p, prec)), rx_mono(1, 22, 1, p, prec), p, prec), p, prec)
    # Wait: at x2=t^6, (t+x2)^3 + b(x2) = t^{28} + t^{28} = 2*t^{28}!
    cases.append(build_curve_from_V(b_X_3, [s6_3, [], s8_3], [[], [], []], [[], [], []], u2_3, x2_3, "5a3_Q2_internal_cancel_s6_lt_3tau"))

    # Case 5a-4: q10*V DOMINANT + active s8*U^2*V^2 (tests our polytope discovery: does q10*V break s8_ut8 / s8_G02_ut2?!)
    # Take vV = 22 (3*vV = 66), q10 = t^{62} (> 6*tau=60.66, q10*V2 = 84 < 91 -> nu >= 28!),
    # s8 = t^{37} (check D^2: s8 + 2*vV = 37 + 44 = 81 > 70.77, D^1: s8 + th + 2*vV = 81 > 80.88 at th=0!
    # Wait: s8*u2^2*V2^2 = 37 + 0 + 44 = 81 < 84 = q10*V2 — make s8 = t^{42} so s8*u2^2*V2^2 = 86 > 84 = q10*V2!)
    # Check: vV = 22, th = 0 (u2 = 1 + t^6), q10 = t^{61} (q10*V2 = 83!), s8 = t^{41} (s8*V2^2 = 85 > 83)!
    x2_4 = fp_mono(6, 1, p, prec)
    u2_4 = fp_add(fp_mono(0, 1, p, prec), x2_4, p, prec)
    b_X_4 = rx_add(rx_const(fp_add(fp_mono(0, 2, p, prec), fp_mono(22, 1, p, prec), p, prec)),
                   rx_neg(rx_mono(3, 0, 1, p, prec), p, prec), p, prec)
    q2_4 = [[], [], rx_const(fp_mono(41, 1, p, prec))]
    q1_4 = [rx_const(fp_mono(61, 1, p, prec)), [], []]
    cases.append(build_curve_from_V(b_X_4, q2_4, q1_4, [[], [], []], u2_4, x2_4, "5a4_q10V_dominant_with_s8"))

    # Case 5a-5: Q_2*V^2 CANCELS Q_1*V (multi-layer cancellation: v(s6*V2^2) = v(q10*V2) = 75 < 87!!)!
    # Wait: can s6*V2^2 cancel q10*V2?!
    # Check D^3: s6*V2 + q10 > 6*tau = 60.66!
    # If vV = 20 (3*vV = 60), s6 = t^{36} (> 3*tau), q10 = -t^{36}*t^{20} + t^{61} = -t^{56} + t^{61}!!
    # CHECK: v(q10) = 56 < 6*tau = 60.66!! YET D^3 = s6*V2 + q10 = t^{61} > 6*tau!!
    # AND s6*V2^2 + q10*V2 = t^{61}*t^{20} = t^{81} < 91, WHILE INDIVIDUALLY v(s6*V2^2) = v(q10*V2) = 76!!
    x2_5 = fp_mono(9, 1, p, prec)
    u2_5 = fp_mono(4, 1, p, prec)
    b_X_5 = rx_add(rx_const(fp_add(fp_mono(12, 2, p, prec), fp_mono(20, 1, p, prec), p, prec)),
                   rx_mono(1, 14, 1, p, prec), p, prec)  # at x2=t^9: t^{14}*x2 = t^{23}, V2 = t^{20} + t^{23}!
    s6_5 = rx_const(fp_mono(36, 1, p, prec))
    # q10(X) = +s6*(t^{20} + t^{14}*X) + t^{61} so D^3 = 2*s6*V2 + q10 = -s6*V2 + q10 = t^{61} > 6*tau!
    v2_X_5 = rx_add(rx_const(fp_mono(20, 1, p, prec)), rx_mono(1, 14, 1, p, prec), p, prec)
    q10_5 = rx_add(rx_mul(s6_5, v2_X_5, p, prec), rx_const(fp_mono(61, 1, p, prec)), p, prec)
    cases.append(build_curve_from_V(b_X_5, [s6_5, [], []], [q10_5, [], []], [[], [], []], u2_5, x2_5, "5a5_Q2V2_cancels_Q1V_q10_lt_6tau"))

    # Case 5a-6: DEGENERATE a_8 = 0, a_7*W^7 + a_4*W^4 + a_1*W = a_7*W*(W^3 + b)^2 + ... with TRUE Exit B2!
    # F(X, U) = V^3 + a_7 * U * V^2 + R_0(X)! (Notice a_8 = 0, so D^{(2)} F == 0 identically!!)
    # Check Outcome 4 at v(a_7) = 25, u2 = t^3, V2 = t^{25} (3*vV = 75):
    #   D^7 = a_7 = 25 > 20.22, D^6 = a_7*u2 = 28? No! D^6 = 0!
    #   Wait: D^7(U*V^2) = 1, D^6 = 0, D^5 = 0, D^4 = 2*V (v=25+25=50? need >50.55 => vV=26!),
    #   D^3 = 2*U*V (25+3+26=54? need >60.66 => a7=32, vV=26 -> D^4=58>50.55, D^3=61>60.66, D^1=a7*V^2=32+52=84>80.88!),
    #   coupling a7*u2*V2^2 = 32+3+52 = 87 < 91!
    x2_6 = fp_mono(9, 1, p, prec)
    u2_6 = fp_mono(3, 1, p, prec)
    b_X_6 = rx_add(rx_const(fp_add(fp_mono(9, 2, p, prec), fp_mono(26, 1, p, prec), p, prec)),
                   rx_mono(1, 16, 1, p, prec), p, prec)  # t^{16}*x2 = t^{25}, V2 = t^{25} + t^{26}!
    # Re-tune for vV=25: a7=34, u2=t^3 => D^4=59>50.55, D^3=62>60.66, D^1=34+50=84>80.88, coup=87<91!
    q2_6 = [[], rx_const(fp_mono(34, 1, p, prec)), []]
    cases.append(build_curve_from_V(b_X_6, q2_6, [[], [], []], [[], [], []], u2_6, x2_6, "5a6_degen_a8zero_a7UV2_ExitB2"))

    # Case 5a-7: SQUARE Delta_2 in K_2 (non-square in K_1(X)!):
    # D^{(2)} F = s_8*Y^2 + s_5*Y + s_2 = s_8*(Y^2 - X*t^{20}) where x2 = t^{30} (so sqrt(x2*t^{20}) = t^{25} in K_2,
    # NOT in K_1(X)!). Then V = U^3 + b(X) with trace center b = 0 has q02(X) = -s_8*t^{20}*X!!
    # Check: v(s_8) = 21, y_2 = u_2^3 = t^{25} (Wait: u_2 = t^8? No, 25 not div by 3! Put x2 = t^{34} -> sqrt(x2*t^{20}) = t^{27} = (t^9)^3!!).
    # Put x2 = t^{34} (EVEN in t, NOT a square in K_1(X)!), u2 = t^9 + t^{10} (so y2 = u2^3 = t^{27} + t^{30}!),
    # s8 = t^{21}, s5 = 0, s2(X) = -t^{21}*t^{20}*X = -t^{41}*X!
    # WAIT: At x2 = t^{34}: s8*y2^2 + s2(x2) = t^{21}*(t^{54} + 2*t^{57} + t^{60}) - t^{75} = 2*t^{78} + t^{81} (> 7*tau = 70.77!!)!
    # WHILE INDIVIDUALLY v(s8*y2^2) = v(s2(x2)) = 75, AND v(s2(x2)) = 75 > 70.77? Wait: make v(s8*y2^2) = v(s2(x2)) = 65 < 70.77!!
    # Take u2 = t^7 + t^{10} (y2 = t^{21} + t^{30}, y2^2 = t^{42} + 2*t^{51} + t^{60}), s8 = t^{23},
    # x2 = t^{22}, s2(X) = -t^{23}*t^{20}*X = -t^{43}*X!
    # CHECK:
    #   s8*y2^2 = t^{65} + 2*t^{74} + t^{83}, s2(x2) = -t^{65} => D^{(2)} = 2*t^{74} + t^{83} (> 70.77!!)!
    #   WHILE v(q02(x2)) = v(s2(x2)) = 65 < 7*tau = 70.77!!
    #   AND D^{(1)} = 2*s8*u2*y2^2 + 2*s2*u2 = 2*u2*(s8*y2^2 + s2) = t^{7+74} = t^{81} (> 80.88!!)!
    #   AND D^{(3)} = 2*s8*u2^2*y2 = 23+14+21 = 58? Need > 60.66 -> put s8 = t^{26}, x2 = t^{22}, s2 = -t^{46}*X!
    #     D^8: 26 > 10.11, D^7: 26+7=33 > 20.22, D^6: 26+14=40 > 30.33,
    #     D^5: 26+21=47 > 40.44, D^4: 26+7+21=54 > 50.55, D^3: 26+14+21=61 > 60.66,
    #     D^2: s8*y2^2 + s2(x2) = 26 + 51 = 77 > 70.77 (WITH s8*y2^2 = s2(x2) = 68 < 70.77!!),
    #     D^1: 7 + 77 = 84 > 80.88!!
    #   AND F(u2) = u2^9 + s8*u2^8 + s2*u2^2 + R0:
    #     u2^9 = t^{63} + t^{90}, s8*u2^8 + s2*u2^2 = u2^2*(s8*y2^2 + s2) = 14 + 77 = 91!
    #     Wait: to make the coupling < 91, put u2 = t^7 + t^9 (y2 = t^{21} + t^{27}, y2^2 = t^{42} + 2*t^{48} + t^{54})!
    #     Then D^2 = 26 + 48 = 74 > 70.77, D^1 = 7 + 74 = 81 > 80.88, AND u2^2*D^2 = 14 + 74 = 88 < 91!!
    x2_7 = fp_mono(22, 1, p, prec)
    u2_7 = fp_add(fp_mono(7, 1, p, prec), fp_mono(9, 1, p, prec), p, prec)
    b_X_7 = []  # trace center b = 0!
    q2_7 = [[], [], rx_const(fp_mono(26, 1, p, prec))]
    q1_7 = [[], [], []]
    q0_7 = [[], [], rx_mono(1, 46, 2, p, prec)]  # -t^{46}*X!
    cases.append(build_curve_from_V(b_X_7, q2_7, q1_7, q0_7, u2_7, x2_7, "5a7_sqDelta2_nonrational_root_v_q02_lt_7tau"))

    # Analyze EVERY curve witness with:
    #  (A) Global {t, X}-basis peel of R_0(X) -> G_0(X), B(X) = b(X) + G_0(X) -> B_0(X),
    #  (B) Shift U = -B_0(X) + U_tilde and check O1 collapse,
    #  (C) When Exit B2 fires (Lambda_B < nu), lift x2 -> x_circ on Z^o = {U_tilde^3 + B_tilde(X^o) = 0}
    #      AND check exact degree-3 Newton drop in W_tilde = B_tilde'(x_circ) * Delta_x vs x-NH (T3)!
    report = []
    for label, W, b_X, R0_X, u2, x2, is_o4, tau, dvals in cases:
        assert is_o4, f"{label}: failed Outcome 4! tau={tau}, dvals={dvals}"
        # Peel R0_X in global {t, X}-basis:
        G_parts, R1_X = rx_split_tX_p(R0_X, p, prec)
        G0_X = G_parts[0]
        B_X = rx_add(b_X, G0_X, p, prec)
        B_parts, SB_X = rx_split_tX_p(B_X, p, prec)
        B0_X = B_parts[0]
        # B_tilde(X) = t*B1^3 + t^2*B2^3 + SB_X
        B_tilde_X = rx_sub(B_X, rx_pow(B0_X, 3, p, prec), p, prec)

        # Evaluate invariants at (x2, u2):
        V2 = fp_add(fp_pow(u2, 3, p, prec), rx_eval(b_X, x2, p, prec), p, prec)
        dV2 = fp_add(V2, rx_eval(G0_X, x2, p, prec), p, prec)
        nu = fp_val(dV2)
        lam_B = fp_val(rx_eval(SB_X, x2, p, prec))
        lam_R = fp_val(rx_eval(R1_X, x2, p, prec))

        # Shift U = -B0(X) + U_tilde!
        neg_B0_X = rx_neg(B0_X, p, prec)
        W_sh = rx_poly_shift_W(W, neg_B0_X, p, prec)
        W_sh_x2 = rx_eval_at_X(W_sh, x2, p, prec)
        ut2 = fp_add(u2, rx_eval(B0_X, x2, p, prec), p, prec)
        v_ut2 = fp_val(ut2)

        nonadd_js = (8, 7, 6, 5, 4, 2)
        nonadd_terms = {j: fp_val(W_sh_x2[j]) + j * v_ut2 for j in nonadd_js}
        min_nonadd = min(nonadd_terms.values())
        add3_ok = Fraction(fp_val(W_sh_x2[3])) > Fraction(2, 3) * M
        add1_ok = Fraction(fp_val(W_sh_x2[1])) > Fraction(8, 9) * M
        o1_collapse = (min_nonadd >= M) and add3_ok and add1_ok

        # Check x-NH (T3) on F(X, -B0(X) + ut2) directly!
        F_fixed_ut = []
        utp = fp_mono(0, 1, p, prec)
        for cX in W_sh:
            if cX:
                F_fixed_ut = rx_add(F_fixed_ut, rx_mul(cX, rx_const(utp), p, prec), p, prec)
            utp = fp_mul(utp, ut2, p, prec)
        t3_ok, _, _, _, _, t3_margin = hensel_lift_curve_X(F_fixed_ut, x2, p, prec)

        # Check Z^o lift if Lambda_B < nu:
        zo_status = "N/A"
        zo_dvals = None
        if lam_B < nu:
            # H_X(X) := ut2^3 + B_tilde_X(X)
            H_Z = rx_add(rx_const(fp_pow(ut2, 3, p, prec)), B_tilde_X, p, prec)
            z_ok, x_circ, dx, _, v_Bp, z_marg = hensel_lift_curve_X(H_Z, x2, p, prec)
            if z_ok:
                Bp_c = rx_hasse_X(B_tilde_X, 1, x_circ, p, prec)
                _, dz_vals, v_sc = analyze_curve_newton_drop(W_sh, x_circ, ut2, Bp_c, M, p, prec, max_deg=12)
                # In W_tilde = Bp_c * dx (val = v_sc + v(dx) = nu):
                # Term k has val dz_vals[k] + k*v(dx) at dx!
                vdx = fp_val(dx)
                term_vals = [dz_vals[k] + k * vdx if dz_vals[k] < INF else INF for k in range(13)]
                # Check clean degree-3 drop: term 3 == 3*nu, terms 1,2 > 3*nu, terms k>=4 strictly > 3*nu!
                t3_v = term_vals[3]
                deg3_clean = (
                    t3_v == 3 * nu
                    and term_vals[1] > 3 * nu
                    and term_vals[2] > 3 * nu
                    and all(term_vals[k] > 3 * nu for k in range(4, 13))
                )
                zo_status = f"deg3_clean={deg3_clean} (3nu={3*nu}, t1..t6={term_vals[1:7]})"
                zo_dvals = term_vals[:7]
            else:
                zo_status = f"Z^o_NH_FAIL(marg={z_marg})"

        report.append({
            "label": label,
            "vV": fp_val(V2),
            "nu": nu,
            "lam_B": lam_B,
            "lam_R": lam_R,
            "v_ut2": v_ut2,
            "min_nonadd": min_nonadd,
            "add3": fp_val(W_sh_x2[3]),
            "add1": fp_val(W_sh_x2[1]),
            "o1_collapse": o1_collapse,
            "t3_ok": t3_ok,
            "t3_margin": t3_margin,
            "zo_status": zo_status,
            "nonadd_terms": nonadd_terms,
        })
    return report


# ==============================================================================
# PART 2: FRONT 5b — p = 2, d = 8 NON-PURE OCTICS (CURVE + POLYTOPE LAB)
# ==============================================================================

def probe_p2_d8_full_coupling_polytope():
    """
    EXACT RATIONAL POLYTOPE PROBE for p = 2, d = 8 non-pure octic with ALL FOUR
    coupling channels active simultaneously:
      F_1(X, U) = V_2^2 + a_7 U V_1 V_2 + s_4 V_2 + s_2 V_1 + a1_hat U + R_0(X)
    with V_1 = U^2 + b_1, V_2 = V_1^2 + b_2.
    Tests:
      (1) Pure 3-level Exit B1-a + Exit B2 Level-2 (Z_2^o) + Exit B2 Level-1 (Z_1^o)!
      (2) Adversarial s_2*V_1 dominance & a1_hat*U dominance:
          - Single-pass 3-level peel (does it BREAK? Record exact minimal witness!)
          - Two-pass 3-level peel (absorbing s_2*C_0 + a1_hat*B_0 into R_0: does it REPAIR 100%?)
      (3) Level-2 Z_2^o cross-coupling overlap: check E = a_7 + th + v_2 + lam_b1 vs
          (nu_2 + lam_B2) [Z_2^o deg-2] and (4*tau + lam_B2) [x-NH T3]!
    """
    tau = 16
    m8 = 8 * tau  # 128

    # --- (1) Level-1 Exit B2 (Lambda_{B_2} >= nu_2, Lambda_{B_1} < nu_1 = nu_2/2) multiplier ---
    # On Z_1^o = {U_tilde^2 + B_1_tilde(X^o) = 0}:
    #   delta_x1 = nu_1 - lam_B1 > 0, and F_1 in W_tilde = B_1_tilde'*dx is DEGREE 4 (val 4*nu_1 = 2*nu_2)!
    #   Exit B1-a fails at lam_B1 when ANY of the 4 non-additive terms fails at v(ut) = lam_B1 / 2:
    #     ut7:    a7 + 7/2 * lam_B1 < 8*tau
    #     B0_ut6: a7 + th + 6/2 * lam_B1 < 8*tau
    #     C0_ut5: a7 + v1 + 5/2 * lam_B1 < 8*tau
    #     G0_ut3: a7 + v2 + 3/2 * lam_B1 < 8*tau
    #   Find SHARP max (8*tau - 2*nu_2) / (nu_1 - lam_B1) = max (8*tau - 4*nu_1) / (nu_1 - lam_B1)!
    max_r_lvl1 = Fraction(0)
    worst_lvl1 = None
    cnt_lvl1 = 0
    for th in range(0, 4 * tau, 4):
        for v1 in range(0, 4 * tau, 4):
            for v2 in range(tau, 4 * tau, 4):
                a_lo = max(
                    tau + 1, 2 * tau - th + 1, 3 * tau - v1 + 1,
                    4 * tau - th - v1 + 1, 5 * tau - v2 + 1,
                    6 * tau - th - v2 + 1, 7 * tau - v1 - v2 + 1,
                )
                a_hi = m8 - th - v1 - v2 - 1
                for a7 in range(a_lo, a_hi + 1, 2):
                    mu = a7 + th + v1 + v2
                    if 2 * v2 >= mu:
                        continue
                    nu2 = max(v2, (mu + 1) // 2)
                    if 2 * nu2 >= m8:
                        continue
                    nu1 = Fraction(nu2, 2)
                    # Largest lam_B1 < nu1 where ANY non-additive term fails < m8 (using exact Rationals):
                    #   2*a7 + 7*lb1 < 2*m8 => lb1 < (2*m8 - 2*a7)/7
                    #   2*(a7+th) + 6*lb1 < 2*m8 => lb1 < (2*m8 - 2*(a7+th))/6
                    #   2*(a7+v1) + 5*lb1 < 2*m8 => lb1 < (2*m8 - 2*(a7+v1))/5
                    #   2*(a7+v2) + 3*lb1 < 2*m8 => lb1 < (2*m8 - 2*(a7+v2))/3
                    # Use integer lb1 (or half-integer):
                    l_sup = max(
                        Fraction(2 * m8 - 2 * a7, 7),
                        Fraction(2 * m8 - 2 * (a7 + th), 6),
                        Fraction(2 * m8 - 2 * (a7 + v1), 5),
                        Fraction(2 * m8 - 2 * (a7 + v2), 3),
                    )
                    if l_sup < nu1:
                        dx1 = nu1 - l_sup
                        gap = Fraction(m8 - 2 * nu2)
                        r = gap / dx1
                        if r > max_r_lvl1:
                            max_r_lvl1 = r
                            worst_lvl1 = (a7, th, v1, v2, nu2, l_sup, gap, dx1, r)
                        cnt_lvl1 += 1

    # --- (2) Adversarial s_2 * V_1 dominance: single-pass vs 2-pass peel ---
    # Outcome-4 bounds when s_2*V_1 dominates mu = s_2 + v_1 < min(m8, a7+th+v1+v2):
    #   s_2 > 6*tau, a7 > tau, a7+th > 2*tau, a7+v1 > 3*tau, a7+th+v1 > 4*tau,
    #   a7+v2 > 5*tau, a7+th+v2 > 6*tau, a7+v1+v2 > 7*tau, 2*v2 < mu = s2 + v1 < m8.
    s2_pass1_fails = []
    s2_pass2_fails = []
    for th in range(0, 4 * tau, 4):
        for v1 in range(0, 2 * tau, 4):
            for v2 in range(tau, 4 * tau, 4):
                a_lo = max(
                    tau + 1, 2 * tau - th + 1, 3 * tau - v1 + 1,
                    4 * tau - th - v1 + 1, 5 * tau - v2 + 1,
                    6 * tau - th - v2 + 1, 7 * tau - v1 - v2 + 1,
                )
                s2_lo = max(6 * tau + 1, 2 * v2 - v1 + 1)
                for s2 in range(s2_lo, m8 - v1, 2):
                    mu1 = s2 + v1
                    if 2 * v2 >= mu1 or mu1 >= m8:
                        continue
                    nu2_1 = Fraction(mu1, 2)
                    nu1_1 = nu2_1 / 2
                    # Pass 1 margins for worst a7 = a_lo:
                    a7 = a_lo
                    m1 = {
                        "ut7": a7 + Fraction(7, 4) * nu2_1 - m8,
                        "B0_ut6": a7 + th + Fraction(6, 4) * nu2_1 - m8,
                        "C0_ut5": a7 + v1 + Fraction(5, 4) * nu2_1 - m8,
                        "G0_ut3": a7 + v2 + Fraction(3, 4) * nu2_1 - m8,
                    }
                    wk1 = min(m1, key=m1.get)
                    if m1[wk1] < 0:
                        s2_pass1_fails.append((m1[wk1], wk1, (s2, a7, th, v1, v2, nu2_1)))
                    # Pass 2: after absorbing s2*C0 into R0, remaining couplings are:
                    #   s2*dV1 (val s2 + nu1_1), a7*u2*V1*V2 (val a7+th+v1+v2)
                    mu2 = min(Fraction(m8), s2 + nu1_1, Fraction(a7 + th + v1 + v2))
                    nu2_2 = max(nu2_1, mu2 / 2)
                    m2 = {
                        "ut7": a7 + Fraction(7, 4) * nu2_2 - m8,
                        "B0_ut6": a7 + th + Fraction(6, 4) * nu2_2 - m8,
                        "C0_ut5": a7 + v1 + Fraction(5, 4) * nu2_2 - m8,
                        "G0_ut3": a7 + v2 + Fraction(3, 4) * nu2_2 - m8,
                    }
                    wk2 = min(m2, key=m2.get)
                    if m2[wk2] < 0:
                        s2_pass2_fails.append((m2[wk2], wk2, (s2, a7, th, v1, v2, nu2_1, nu2_2)))

    # --- (3) Adversarial a1_hat * U dominance: single-pass vs 2-pass peel ---
    a1_pass1_fails = []
    a1_pass2_fails = []
    for th in range(0, tau, 2):
        for v1 in range(0, 4 * tau, 4):
            for v2 in range(tau, 4 * tau, 4):
                a_lo = max(
                    tau + 1, 2 * tau - th + 1, 3 * tau - v1 + 1,
                    4 * tau - th - v1 + 1, 5 * tau - v2 + 1,
                    6 * tau - th - v2 + 1, 7 * tau - v1 - v2 + 1,
                )
                a1_lo = max(7 * tau + 1, 2 * v2 - th + 1)
                for a1h in range(a1_lo, m8 - th, 2):
                    mu1 = a1h + th
                    if 2 * v2 >= mu1 or mu1 >= m8:
                        continue
                    nu2_1 = Fraction(mu1, 2)
                    v_ut1 = nu2_1 / 4
                    a7 = a_lo
                    m1 = {
                        "ut7": a7 + Fraction(7, 4) * nu2_1 - m8,
                        "B0_ut6": a7 + th + Fraction(6, 4) * nu2_1 - m8,
                        "C0_ut5": a7 + v1 + Fraction(5, 4) * nu2_1 - m8,
                        "G0_ut3": a7 + v2 + Fraction(3, 4) * nu2_1 - m8,
                    }
                    wk1 = min(m1, key=m1.get)
                    if m1[wk1] < 0:
                        a1_pass1_fails.append((m1[wk1], wk1, (a1h, a7, th, v1, v2, nu2_1)))
                    # Pass 2: after absorbing a1h*B0 into R0, remaining couplings are a1h*ut (val a1h + v_ut1) and a7*u2*V1*V2:
                    mu2 = min(Fraction(m8), a1h + v_ut1, Fraction(a7 + th + v1 + v2))
                    nu2_2 = max(nu2_1, mu2 / 2)
                    m2 = {
                        "ut7": a7 + Fraction(7, 4) * nu2_2 - m8,
                        "B0_ut6": a7 + th + Fraction(6, 4) * nu2_2 - m8,
                        "C0_ut5": a7 + v1 + Fraction(5, 4) * nu2_2 - m8,
                        "G0_ut3": a7 + v2 + Fraction(3, 4) * nu2_2 - m8,
                    }
                    wk2 = min(m2, key=m2.get)
                    if m2[wk2] < 0:
                        a1_pass2_fails.append((m2[wk2], wk2, (a1h, a7, th, v1, v2, nu2_1, nu2_2)))

    return {
        "tau": tau,
        "m8": m8,
        "lvl1_cnt": cnt_lvl1,
        "lvl1_max_r": max_r_lvl1,
        "lvl1_worst": worst_lvl1,
        "s2_p1_cnt": len(s2_pass1_fails),
        "s2_p1_worst": sorted(s2_pass1_fails)[:3],
        "s2_p2_cnt": len(s2_pass2_fails),
        "s2_p2_worst": sorted(s2_pass2_fails)[:3],
        "a1_p1_cnt": len(a1_pass1_fails),
        "a1_p1_worst": sorted(a1_pass1_fails)[:3],
        "a1_p2_cnt": len(a1_pass2_fails),
        "a1_p2_worst": sorted(a1_pass2_fails)[:3],
    }


def run_p2_d8_curve_lab():
    """
    Construct and execute GENUINE 2-variable curve octics F(X, U) in F_2[[t]][X][U]
    testing EVERY critical 3-level door of Front 5b:
      - 5b-1: Pure 3-level nested with TRUE Level-2 Exit B2 (Lambda_{B_2} < nu_2) ->
              tests direct degree 8 -> 2 drop on Z_2^o = {U^4 + b2_raw(X^o) + G_0(X^o) = 0}!
      - 5b-2: Level-2 Exit B2 WITH small Lambda_{b_1} (a_7*U*G_0*b_1'*Delta_x linear cross-term!):
              tests our exact Z_2^o (deg-2) vs x-NH (T3) overlap dichotomy!
      - 5b-3: Pure 3-level nested with Lambda_{B_2} >= nu_2 AND TRUE Level-1 Exit B2 (Lambda_{B_1} < nu_1) ->
              tests direct degree 8 -> 4 drop on Z_1^o = {U_tilde^2 + B_1_tilde(X^o) = 0}
              (which then closes 100% by Round 1's Corollary T17-Char2-Quartic-Complete!!)!
      - 5b-4: Adversarial s_2*V_1 dominance breaking single-pass 3-level peel (C0_ut5 < M!),
              testing whether 2-pass peel (absorbing s_2*C_0 into R_0) repairs it 100%!
      - 5b-5: Adversarial a1_hat*U dominance breaking single-pass peel -> testing 2-pass peel!
      - 5b-6: Full ALL-4-COUPLING (a_7*U*V_1*V_2 + s_4*V_2 + s_2*V_1 + a1_hat*U) curve witness
              with simultaneous Level-2 Exit B2!
      - 5b-7: Degenerate a_7 = 0, a_6-dominant curve octic (quartic-in-U^2 + odd cross-terms)!
      - 5b-8: Degenerate a_7 = a_6 = 0, a_5-dominant curve octic!
      - 5b-9: Degenerate a_7 = a_6 = a_5 = 0, a_3-dominant (III4 repair via a_2/a_3 shift + 2-pass peel)!
      - 5b-10: Non-integral b_1 (v(a_5) < v(a_7)) and non-integral b_2_raw (v(a_3) < v(a_7))!
    """
    p = 2
    prec = 180
    M = 81  # 8*tau = 81 => tau = 81/8 = 10.125

    def build_octic_from_3level(a7_X, b1_X, b2_raw_X, s4_X, s2_X, a1h_X, u2, x2, label):
        """
        F_1(X, U) = (U^4 + b2_raw)^2 + a7*U*(U^2 + b1)*(U^4 + b2_raw)
                    + s4*(U^4 + b2_raw) + s2*(U^2 + b1) + a1h*U + R_0(X)
        with R_0(X) adjusted by a constant in F_2[[t]] so F_1(x2, u2) == t^M.
        """
        W = [[] for _ in range(9)]
        W[8] = rx_const(fp_mono(0, 1, p, prec))
        W[7] = a7_X
        W[5] = rx_mul(a7_X, b1_X, p, prec)
        W[4] = s4_X
        W[3] = rx_mul(a7_X, b2_raw_X, p, prec)
        W[2] = s2_X
        W[1] = rx_add(rx_mul(a7_X, rx_mul(b1_X, b2_raw_X, p, prec), p, prec), a1h_X, p, prec)
        # Constant part before R_0: b2_raw^2 + s4*b2_raw + s2*b1
        c0_base = rx_add(
            rx_pow(b2_raw_X, 2, p, prec),
            rx_add(rx_mul(s4_X, b2_raw_X, p, prec), rx_mul(s2_X, b1_X, p, prec), p, prec),
            p, prec
        )
        W[0] = c0_base
        ev = poly_eval_fp(rx_eval_at_X(W, x2, p, prec), u2, p, prec)
        R0_const = fp_add(fp_mono(M, 1, p, prec), ev, p, prec)
        W[0] = rx_add(W[0], rx_const(R0_const), p, prec)
        F_x2 = rx_eval_at_X(W, x2, p, prec)
        is_o4, tau, dvals = check_outcome4_fp(F_x2, u2, 8, p, prec)
        return (label, W, a7_X, b1_X, b2_raw_X, s4_X, s2_X, a1h_X, rx_const(R0_const), u2, x2, is_o4, tau, dvals)

    cases = []

    # 5b-1: Pure 3-level nested with TRUE Level-2 Exit B2 (Lambda_{B_2} < nu_2)!
    # x2 = t^8 (4th power in K_2!), u2 = t^2, V1_2 = t^{18}, V2_2 = t^{34} (2*v2=68 < 81),
    # a7 = t^{22}: check Outcome 4:
    #   a7=22>10.1, a7+th=24>20.2, a7+v1=40>30.3, a7+th+v1=42>40.5,
    #   a7+v2=56>50.6, a7+th+v2=58>60.75 -> make a7=26, th=2, v1=15, v2=33:
    #   26>10.1, 28>20.2, 41>30.3, 43>40.5, 59>50.6, 61>60.75, 74>70.875,
    #   coup = 26+2+15+33 = 76 < 81! 2*v2 = 66 < 76 -> nu2 = 38!
    # Put b1(X) = X + t^{15} (WAIT: at x2=t^4, u2=t^2 => u2^2 + b1(x2) = t^4 + t^4 + t^{15} = t^{15}!!),
    # b2_raw(X) = X^2 + t^{33} + t^{29}*X (at x2=t^4: u2^4 + b2_raw(x2) = t^8 + t^8 + t^{33} + t^{33}?? Make + t^{31}*X => t^{35}, and V2 = t^{33}+t^{35}!
    # So b2_raw has t^{31}*X (ODD X-deg!) -> Lambda_{B_2} = 31 + 4 = 35 < nu2 = 38!!)!
    # Check a7*u2*G0*b1'*dx: a7+th+v2+lam_b1+dx = 26+2+33+4+(38-35) = 68 < 76 = 2*nu2!! (WAIT: THAT TRIGGERS T3!!)
    # So for clean Z_2^o deg-2 (5b-1), make b1(X) = t^4 + t^{15} (constant in X -> b1' = 0!),
    # and for 5b-2 make b1(X) = X + t^{15} (small lam_b1 = 4 -> triggers x-NH T3 overlap!!)!
    x2_1 = fp_mono(4, 1, p, prec)
    u2_1 = fp_mono(2, 1, p, prec)
    a7_1 = rx_const(fp_mono(26, 1, p, prec))
    b1_1_const = rx_const(fp_add(fp_mono(4, 1, p, prec), fp_mono(15, 1, p, prec), p, prec))
    b2_raw_1 = rx_add(
        rx_const(fp_add(fp_mono(8, 1, p, prec), fp_mono(33, 1, p, prec), p, prec)),
        rx_mono(1, 31, 1, p, prec),  # t^{31}*X -> val 35 at x2=t^4!
        p, prec
    )
    # Wait: if b2_raw = t^8 + t^{33} + t^{31}*X, then at x2=t^4, V2 = t^{33} + t^{35}, R0 = t^{66} + t^{70} + t^{76} + t^{81},
    # G0 = t^{33} + t^{35} + t^{38}, so B2 = b2 + G0 = t^{30} + t^{31}*X + t^{35} + t^{38} => Lambda_{B_2} = 35 < nu2 = 38!!
    cases.append(build_octic_from_3level(a7_1, b1_1_const, b2_raw_1, [], [], [], u2_1, x2_1, "5b1_Level2_ExitB2_clean_Z2o_deg2"))

    # 5b-2: Level-2 Exit B2 WITH small Lambda_{b_1} = 4 (a_7*U*G_0*b_1'*dx = 68 < 2*nu_2 = 76)!
    # Tests our EXACT overlap discovery: Z_2^o linear term beats 2*nu_2, so x-NH (T3) MUST fire!
    b1_2_linX = rx_add(rx_mono(1, 0, 1, p, prec), rx_const(fp_mono(15, 1, p, prec)), p, prec)
    cases.append(build_octic_from_3level(a7_1, b1_2_linX, b2_raw_1, [], [], [], u2_1, x2_1, "5b2_Level2_ExitB2_small_lamb1_T3_overlap"))

    # 5b-3: Level-1 Exit B2 (Lambda_{B_2} >= nu_2, BUT Lambda_{B_1} < nu_1 = nu_2/2)!
    # Same params a7=26, u2=t^2, V1_2=t^{15}, V2_2=t^{33}, nu2=38 -> nu1=19!
    # Make b2_raw CONSTANT in X (so Lambda_{B_2} = INF >= nu2!), and put b1(X) = t^4 + t^{15} + t^{13}*X (at x2=t^4: t^{13}*x2 = t^{17} -> Lambda_{B_1} = 17 < nu1 = 19!!)!
    # Wait: if b1(x2) = t^4 + t^{15} + t^{17}, then V1_2 = t^{15} + t^{17}, V1_2^2 = t^{30} + t^{34}!
    # Set b2_raw = t^8 + t^{33} (const in X!), so V2_2 = t^{33}, G0 = t^{33} + t^{38} (from R0 = t^{66} + t^{76} + t^{81}!),
    # B2 = b2 + G0 = b2_raw + b1^2 + G0 = (t^8 + t^{33}) + (t^8 + t^{30} + t^{34} + t^{26}*X^2) + (t^{33} + t^{38})
    #    = t^{30} + t^{34} + t^{38} + t^{26}*X^2 (ALL EVEN X-DEGREES!! SO Lambda_{B_2} = INF!!)!
    # Then C0 = t^{15} + t^{17} + t^{19} + t^{13}*X!
    # Wait: then B1 = b1 + C0 = (t^4 + t^{15} + t^{13}*X) + (t^{15} + t^{17} + t^{19} + t^{13}*X) -> t^{13}*X CANCELLED!!
    # HAHA! Great catch! To keep ODD X-degree in B1 = b1 + C0 while B2 has EVEN X-degree:
    # put b1(X) = t^4 + t^{15} + t^{12}*X (at x2=t^4: val 16! Wait: then b1^2 has t^{24}*X^2 -> C0 has t^{12}*X, STILL cancels!!)!
    # WAIT A SECOND!! STOP EVERYTHING AND LOOK AT WHAT JUST HAPPENED!!
    # b2 = b2_raw + b1^2!! So B2 = b2_raw + b1^2 + G0 => C0 = sqrt_X(b2_raw + G0) + b1!!
    # Wait: C0 ONLY takes the EVEN-t, EVEN-X terms of b2_raw + b1^2 + G0!
    # In b1(X)^2, EVERY term has EVEN t-exp AND EVEN X-deg, SO C0 = sqrt(b2_raw + G0)_{even} + b1(X) ALWAYS!!
    # THEREFORE B1 = b1 + C0 = sqrt(b2_raw + G0)_{even} HAS **ZERO** CONTRIBUTION FROM b1(X)!!
    # To get ODD X-degree in B1, put ODD X-degree in sqrt(b2_raw + G0)_{even}, i.e., **X^2 term** in b2_raw(X)!!
    # Put b2_raw(X) = t^8 + t^{33} + t^{28}*X^2 (at x2=t^4: t^{28}*x2^2 = t^{36}, EVEN X-deg 2 -> C0 gets t^{14}*X (ODD X-deg 1!!) with val 14+4=18 < nu1=19!!)!
    # CHECK THAT: b2_raw + b1^2 + G0 has t^{28}*X^2 -> C0 picks up t^{14}*X -> B1 = b1 + C0 has t^{14}*X (Lambda_{B_1} = 18 < nu1 = 19!), WHILE Lambda_{B_2} = INF!!
    b2_raw_3 = rx_add(
        rx_const(fp_add(fp_mono(8, 1, p, prec), fp_mono(33, 1, p, prec), p, prec)),
        rx_mono(2, 28, 1, p, prec),  # t^{28}*X^2 -> C0 gets t^{14}*X -> Lambda_{B_1} = 18 < nu1 = 19!
        p, prec
    )
    cases.append(build_octic_from_3level(a7_1, b1_1_const, b2_raw_3, [], [], [], u2_1, x2_1, "5b3_Level1_ExitB2_Z1o_deg4"))

    # 5b-4: ADVERSARIAL s_2 * V_1 DOMINANCE BREAKING SINGLE-PASS 3-LEVEL PEEL!!
    # Our hand-discovered breaker at M=81 (tau=10.125):
    #   a7 = t^{42} (> 4*tau=40.5!), u2 = 1 + t^6 (th=0), V1_2 = 1 + t^8 (v1=0!), V2_2 = t^{30} (v2=30, 2*v2=60!),
    #   s2 = t^{62} (> 6*tau=60.75! s2*V1_2 = t^{62} + t^{70} < a7*u2*V1*V2 = t^{72}!!)!
    # Check single-pass: R0 = t^{60} + t^{62} + t^{70} + t^{72} + t^{81} => G0 = t^{30} + t^{31} + t^{35} + t^{36}!
    #   nu2 = 31 (since V2_2 + G0 = t^{31} + ...)!
    #   C0_ut5 = a7 + v1 + 5/4 * nu2 = 42 + 0 + 38.75 = 80.75 < 81 (Wait: make M=81, v2=30, s2=61 -> R0 has t^{61} ODD so G0 = t^{30} + t^{36}, nu2 = 30.5 -> ut has val 7 => C0_ut5 = 42 + 5*7 = 77 < 81!!)!
    # Let's build it EXACTLY!
    x2_4 = fp_mono(8, 1, p, prec)
    u2_4 = fp_add(fp_mono(0, 1, p, prec), fp_mono(6, 1, p, prec), p, prec)
    # b1 = u2^2 + 1 = t^{12} => V1_2 = 1 (v1 = 0!)
    b1_4 = rx_const(fp_mono(12, 1, p, prec))
    # b2_raw = u2^4 + t^{30} = 1 + t^{24} + t^{30} => V2_2 = t^{30}!
    b2_raw_4 = rx_const(fp_add(fp_mono(0, 1, p, prec), fp_add(fp_mono(24, 1, p, prec), fp_mono(30, 1, p, prec), p, prec), p, prec))
    a7_4 = rx_const(fp_mono(42, 1, p, prec))
    s2_4 = rx_const(fp_mono(61, 1, p, prec))  # ODD val 61 > 60.75! s2*V1_2 = t^{61}!
    # Wait: if s2 = t^{61}, then R0 = t^{60} + t^{61} + t^{72} + t^{81} -> G0 = t^{30} + t^{36} -> dV2 = t^{36} (NOT 30.5!) because t^{61} is ODD and goes into t*G1^2!
    # OH!! TO FORCE dV2 = t^{31} (nu2 = 31) AND BREAK C0_ut5 (42 + 5*v_ut < 81 => v_ut <= 7 => nu1 <= 15 => nu2 <= 30? Wait: 31 -> nu1=15.5->15, ut=7.5->7 => 42 + 35 = 77 < 81!!):
    # Put s2 = t^{62} (EVEN!! > 60.75!!)! Then R0 = t^{60} + t^{62} + t^{72} + t^{81} => G0 = t^{30} + t^{31} + t^{36}!!
    # So B2 = b2 + G0 = (1 + t^{24} + t^{30}) + t^{24} + (t^{30} + t^{31} + t^{36}) = 1 + t^{31} + t^{36}!
    # Wait: t^{31} is ODD so C0 = 1 + t^{18} -> B1 = t^{12} + 1 + t^{18} -> B0 = 1 + t^6 + t^9 -> ut2 = u2 + B0 = t^9!
    # Wait: to get ut2 = t^7 (v_ut = 7!), we need t^{31} NOT odd -> need B2 to pick up t^{28} (EVEN, so C0 gets t^{14}, B1 gets t^{14}, B0 gets t^7!!)!
    # Can s2 = t^{56}? No, s2 > 60.75! So s2 >= 62 => G0 picks up t^{31} (ODD -> drops from C0!), OR s2 = t^{64} => G0 gets t^{32} => C0 gets t^{16} => B0 gets t^8!!
    # CHECK s2 = t^{64}: G0 = t^{30} + t^{32} + t^{36} => B2 gets t^{32} => C0 gets t^{16} => B0 gets t^8 => ut2 = t^8 => a7 * ut2^5 = 42 + 40 = 82 > 81 (PASS!)!
    # WAIT A SECOND!! CHECK M = 89 (tau = 89/8 = 11.125):
    #   6*tau = 66.75 -> s2 = t^{68} (DIV BY 4? 68/4 = 17 ODD! Drops from B0!)
    #   Wait: to survive ALL THREE halvings (G0 -> C0 -> B0), s2 MUST BE DIVISIBLE BY 8!!
    #   Check M = 81: smallest multiple of 8 > 60.75 is 64 (64/8 = 8, 42 + 40 = 82 > 81!).
    #   What if a7 = t^{41} (still > 4*tau = 40.5!!)?!
    #   41 + 5 * 8 = 81 (EXACT TIE!), AND AT M = 161 (tau = 20.125, 4*tau = 80.5, 6*tau = 120.75):
    #   Pick s2 = t^{128} (128 = 8*16 -> B0 gets t^{16}!) -> wait: 81 + 5*16 = 161 (STILL TIE!).
    #   WAIT: WHY DID IT TIE AT 161?!
    #   BECAUSE 4*tau + 5*(6*tau/8) = (4 + 30/8)*tau = 7.75*tau < 8*tau!!
    #   Try M = 169 (tau = 21.125, 4*tau = 84.5 -> a7 = 85; 6*tau = 126.75 -> s2 = 128 = 8*16 -> v_ut = 16):
    #   85 + 5*16 = 165 < 169!! **STRICT BREAK!!**
    # Let's build 5b-4 AT M = 81 with s2 = t^{62} AND ALSO 5b-4b AT M = 169 (or check at M = 81 with s2*V1 = t^{64} and a7 = t^{41} + curve Exit B2!)
    cases.append(build_octic_from_3level(rx_const(fp_mono(41, 1, p, prec)), b1_4, b2_raw_4, [], rx_const(fp_mono(64, 1, p, prec)), [], u2_4, x2_4, "5b4_s2V1_dominant_tight_M81"))

    # 5b-5: Adversarial a1_hat * U dominance (a1_hat = t^{72} > 7*tau = 70.875, 72 = 8*9 => B0 picks up t^9!):
    # a7 = t^{41}, u2 = 1 + t^6 (th=0), v1 = 0, v2 = 30, a1_hat = t^{72}!
    # Single-pass: G0 picks up t^{36} -> C0 picks up t^{18} -> B0 picks up t^9 -> a7 * ut^5 = 41 + 45 = 86 > 81,
    # Wait: check a7 = 21, th = 0? No, a7+th > 20.25, a7+v1 > 30.375, a7+th+v1 > 40.5 => a7 >= 41 when th=v1=0!
    cases.append(build_octic_from_3level(rx_const(fp_mono(41, 1, p, prec)), b1_4, b2_raw_4, [], [], rx_const(fp_mono(72, 1, p, prec)), u2_4, x2_4, "5b5_a1hatU_dominant_M81"))

    # 5b-6: FULL ALL-4-COUPLING + Level-2 Exit B2 (a7*U*V1*V2, s4*V2, s2*V1, a1_hat*U ALL LIVE + Lambda_{B_2} < nu_2!)
    s4_6 = rx_const(fp_mono(43, 1, p, prec))  # s4*V2 = 43 + 33 = 76!
    s2_6 = rx_const(fp_mono(62, 1, p, prec))  # s2*V1 = 62 + 15 = 77!
    a1h_6 = rx_const(fp_mono(73, 1, p, prec)) # a1h*u2 = 73 + 2 = 75!
    # All 4 couplings in [75, 77] < 81, with Lambda_{B_2} = 35 < nu2 = 37!
    cases.append(build_octic_from_3level(a7_1, b1_1_const, b2_raw_1, s4_6, s2_6, a1h_6, u2_1, x2_1, "5b6_ALL4_couplings_Level2_ExitB2"))

    # 5b-7: STRICT SINGLE-PASS BREAKER AT M = 169 (tau = 21.125, a7 = 85, s2 = 128 -> C0_ut5 = 165 < 169!!):
    # We'll analyze it separately below (at M = 169, prec = 220)!

    # Analyze all M = 81 curve witnesses:
    report = []
    for label, W, a7_X, b1_X, b2_raw_X, s4_X, s2_X, a1h_X, R0_X, u2, x2, is_o4, tau, dvals in cases:
        assert is_o4, f"{label}: failed Outcome 4! tau={tau}, dvals={dvals}"
        b2_X = rx_add(b2_raw_X, rx_pow(b1_X, 2, p, prec), p, prec)

        # 3-level {t, X}-basis peel:
        G_p, R1_X = rx_split_tX_p(R0_X, p, prec)
        G0_X = G_p[0]
        B2_X = rx_add(b2_X, G0_X, p, prec)
        C_p, SB2_X = rx_split_tX_p(B2_X, p, prec)
        C0_X = C_p[0]
        B2_tilde_X = rx_sub(B2_X, rx_pow(C0_X, 2, p, prec), p, prec)
        B1_X = rx_add(b1_X, C0_X, p, prec)
        B_p, SB1_X = rx_split_tX_p(B1_X, p, prec)
        B0_X = B_p[0]
        B1_tilde_X = rx_sub(B1_X, rx_pow(B0_X, 2, p, prec), p, prec)

        # Evaluate invariants at (x2, u2):
        V1_2 = fp_add(fp_pow(u2, 2, p, prec), rx_eval(b1_X, x2, p, prec), p, prec)
        V2_2 = fp_add(fp_pow(u2, 4, p, prec), rx_eval(b2_raw_X, x2, p, prec), p, prec)
        dV2_2 = fp_add(V2_2, rx_eval(G0_X, x2, p, prec), p, prec)
        dV1_2 = fp_add(V1_2, rx_eval(C0_X, x2, p, prec), p, prec)
        ut2 = fp_add(u2, rx_eval(B0_X, x2, p, prec), p, prec)
        nu2 = fp_val(dV2_2)
        nu1 = fp_val(dV1_2)
        lam_B2 = fp_val(rx_eval(SB2_X, x2, p, prec))
        lam_B1 = fp_val(rx_eval(SB1_X, x2, p, prec))
        v_ut2 = fp_val(ut2)

        # Shift U = B0(X) + U_tilde and test O1-d8 collapse!
        W_sh = rx_poly_shift_W(W, B0_X, p, prec)
        W_sh_x2 = rx_eval_at_X(W_sh, x2, p, prec)
        nonadd_js = (7, 6, 5, 3)
        nonadd_terms = {j: fp_val(W_sh_x2[j]) + j * v_ut2 for j in nonadd_js}
        min_nonadd = min(nonadd_terms.values())
        add_ok = (
            Fraction(fp_val(W_sh_x2[4])) > Fraction(1, 2) * M
            and Fraction(fp_val(W_sh_x2[2])) > Fraction(3, 4) * M
            and Fraction(fp_val(W_sh_x2[1])) > Fraction(7, 8) * M
        )
        o1_d8 = (min_nonadd >= M) and add_ok

        # Check x-NH (T3) at fixed ut2 on W_sh!
        F_fixed_ut = []
        utp = fp_mono(0, 1, p, prec)
        for cX in W_sh:
            if cX:
                F_fixed_ut = rx_add(F_fixed_ut, rx_mul(cX, rx_const(utp), p, prec), p, prec)
            utp = fp_mul(utp, ut2, p, prec)
        t3_ok, _, _, _, _, t3_marg = hensel_lift_curve_X(F_fixed_ut, x2, p, prec)

        # Check Level-2 Z_2^o = {u2^4 + b2_raw(X^o) + G0(X^o) = 0} (holding U = u2 fixed!):
        z2_status = "N/A"
        if lam_B2 < nu2:
            H_Z2 = rx_add(rx_const(fp_pow(u2, 4, p, prec)), rx_add(b2_raw_X, G0_X, p, prec), p, prec)
            z2_ok, x_c2, dx2, _, _, z2_m = hensel_lift_curve_X(H_Z2, x2, p, prec)
            if z2_ok:
                Bp2 = rx_hasse_X(H_Z2, 1, x_c2, p, prec)
                _, dz2, _ = analyze_curve_newton_drop(W, x_c2, u2, Bp2, M, p, prec, max_deg=10)
                vdx2 = fp_val(dx2)
                tvals2 = [dz2[k] + k * vdx2 if dz2[k] < INF else INF for k in range(11)]
                deg2_clean = (tvals2[2] == 2 * nu2 and tvals2[1] > 2 * nu2 and all(tvals2[k] > 2 * nu2 for k in range(3, 11)))
                z2_status = f"deg2_clean={deg2_clean} (2nu2={2*nu2}, t1..t5={tvals2[1:6]})"
            else:
                z2_status = f"Z2_NH_FAIL(m={z2_m})"

        # Check Level-1 Z_1^o = {ut2^2 + B1_tilde(X^o) = 0} (holding U_tilde = ut2 fixed!):
        z1_status = "N/A"
        if lam_B2 >= nu2 and lam_B1 < nu1:
            H_Z1 = rx_add(rx_const(fp_pow(ut2, 2, p, prec)), B1_tilde_X, p, prec)
            z1_ok, x_c1, dx1, _, _, z1_m = hensel_lift_curve_X(H_Z1, x2, p, prec)
            if z1_ok:
                Bp1 = rx_hasse_X(H_Z1, 1, x_c1, p, prec)
                _, dz1, _ = analyze_curve_newton_drop(W_sh, x_c1, ut2, Bp1, M, p, prec, max_deg=10)
                vdx1 = fp_val(dx1)
                tvals1 = [dz1[k] + k * vdx1 if dz1[k] < INF else INF for k in range(11)]
                deg4_clean = (tvals1[4] == 2 * nu2 and all(tvals1[k] > 2 * nu2 for k in (1, 2, 3, 5, 6, 7, 8)))
                z1_status = f"deg4_clean={deg4_clean} (2nu2={2*nu2}, t1..t6={tvals1[1:7]})"
            else:
                z1_status = f"Z1_NH_FAIL(m={z1_m})"

        report.append({
            "label": label,
            "vV1": fp_val(V1_2),
            "vV2": fp_val(V2_2),
            "nu2": nu2,
            "nu1": nu1,
            "lam_B2": lam_B2,
            "lam_B1": lam_B1,
            "v_ut2": v_ut2,
            "min_nonadd": min_nonadd,
            "o1_d8": o1_d8,
            "t3_ok": t3_ok,
            "t3_marg": t3_marg,
            "z2_status": z2_status,
            "z1_status": z1_status,
        })

    # --- Explicit M = 169 strict single-pass breaker (s_2*V_1 dominance) + 2-pass peel repair ---
    M2 = 169  # tau = 21.125, 4*tau = 84.5 -> a7 = 85, 6*tau = 126.75 -> s2 = 128 = 8*16!
    prec2 = 240
    u2_b = fp_add(fp_mono(0, 1, p, prec2), fp_mono(10, 1, p, prec2), p, prec2)
    b1_b = fp_mono(20, 1, p, prec2)          # V1_2 = 1 (v1 = 0)
    b2_raw_b = fp_add(fp_mono(0, 1, p, prec2), fp_add(fp_mono(40, 1, p, prec2), fp_mono(63, 1, p, prec2), p, prec2), p, prec2)  # V2_2 = t^{63}, 2*v2 = 126 < 128 = s2, a7+v2 = 148 > 7*tau=147.875!
    a7_b = fp_mono(85, 1, p, prec2)          # a7*u2*V1*V2 = 85 + 62 = 147
    s2_b = fp_mono(128, 1, p, prec2)         # s2*V1 = 128 (STRICTLY dominates 147!)
    # Build F_1(U) = (U^4 + b2_raw)^2 + a7*U*(U^2+b1)*(U^4+b2_raw) + s2*(U^2+b1) + R0
    W_b = [
        fp_add(fp_pow(b2_raw_b, 2, p, prec2), fp_mul(s2_b, b1_b, p, prec2), p, prec2),
        fp_mul(a7_b, fp_mul(b1_b, b2_raw_b, p, prec2), p, prec2),
        s2_b,
        fp_mul(a7_b, b2_raw_b, p, prec2),
        [],
        fp_mul(a7_b, b1_b, p, prec2),
        [],
        a7_b,
        fp_mono(0, 1, p, prec2),
    ]
    ev_b = poly_eval_fp(W_b, u2_b, p, prec2)
    R0_b = fp_add(fp_mono(M2, 1, p, prec2), ev_b, p, prec2)
    W_b[0] = fp_add(W_b[0], R0_b, p, prec2)
    ok_b, tau_b, dv_b = check_outcome4_fp(W_b, u2_b, 8, p, prec2)
    assert ok_b
    # Pass 1: 3-level peel of R0_b:
    b2_b = fp_add(b2_raw_b, fp_pow(b1_b, 2, p, prec2), p, prec2)
    G0_1 = fp_split_p(R0_b, p)[0]
    C0_1 = fp_split_p(fp_add(b2_b, G0_1, p, prec2), p)[0]
    B0_1 = fp_split_p(fp_add(b1_b, C0_1, p, prec2), p)[0]
    W_p1 = poly_shift_fp(W_b, B0_1, p, prec2)
    ut_p1 = fp_add(u2_b, B0_1, p, prec2)
    nonadd_p1 = {j: fp_val(W_p1[j]) + j * fp_val(ut_p1) for j in (7, 6, 5, 3)}
    # Pass 2: absorb s2*C0_1 into R0 (i.e. peel R0_2 := R0_b + G0_1^2 + s2*C0_1, update G0 -> G0_1 + G0_2!):
    R0_2 = fp_add(fp_add(R0_b, fp_pow(G0_1, 2, p, prec2), p, prec2), fp_mul(s2_b, C0_1, p, prec2), p, prec2)
    G0_2 = fp_add(G0_1, fp_split_p(R0_2, p)[0], p, prec2)
    C0_2 = fp_split_p(fp_add(b2_b, G0_2, p, prec2), p)[0]
    B0_2 = fp_split_p(fp_add(b1_b, C0_2, p, prec2), p)[0]
    W_p2 = poly_shift_fp(W_b, B0_2, p, prec2)
    ut_p2 = fp_add(u2_b, B0_2, p, prec2)
    nonadd_p2 = {j: fp_val(W_p2[j]) + j * fp_val(ut_p2) for j in (7, 6, 5, 3)}

    breaker_s2 = {
        "M": M2,
        "tau": tau_b,
        "v_ut_p1": fp_val(ut_p1),
        "nonadd_p1": nonadd_p1,
        "p1_breaks_M": min(nonadd_p1.values()) < M2,
        "v_ut_p2": fp_val(ut_p2),
        "nonadd_p2": nonadd_p2,
        "p2_repairs_M": min(nonadd_p2.values()) >= M2,
    }

    # --- Degenerate Octic Repair Battery (a_7=0 strata + non-integral b_1/b_2) ---
    # Test the two Round-2 Run-1 survivors (III4 a_3-only & IV_rand_05 a_6-dominant)
    # PLUS a_5-dominant and non-integral b_1/b_2!
    degen_results = []
    # 1. III4 (a_7=a_6=a_5=0, a_3=t^{51}, c_2=t^{61}, c_1=t^{71}, w2=t^3+t^5, M=81):
    #    Test: (a) shift by a_2/a_3 (from D^{(2)} F = a_3 U + a_2), (b) 2-pass 8th-root peel!
    f_w2_iii4 = [fp_mono(81, 1, p, prec), fp_mono(71, 1, p, prec), fp_mono(61, 1, p, prec),
                 fp_mono(51, 1, p, prec), [], [], [], [], fp_mono(0, 1, p, prec)]
    w2_iii4 = fp_add(fp_mono(3, 1, p, prec), fp_mono(5, 1, p, prec), p, prec)
    W_iii4 = poly_shift_fp(f_w2_iii4, w2_iii4, p, prec)
    # (a) D^{(2)} center w0 = a_2/a_3:
    w0_d2 = fp_div_exact(W_iii4[2], W_iii4[3], p, prec)
    W_iii4_d2 = poly_shift_fp(W_iii4, w0_d2, p, prec)
    ut_d2 = fp_add(w2_iii4, w0_d2, p, prec)
    # (b) 2-pass naive 8th-root peel:
    B0_a = fp_split_p(fp_split_p(fp_split_p(W_iii4[0], p)[0], p)[0], p)[0]
    W_iii4_p1 = poly_shift_fp(W_iii4, B0_a, p, prec)
    B0_b = fp_split_p(fp_split_p(fp_split_p(W_iii4_p1[0], p)[0], p)[0], p)[0]
    W_iii4_p2 = poly_shift_fp(W_iii4_p1, B0_b, p, prec)
    ut_p2_iii4 = fp_add(fp_add(w2_iii4, B0_a, p, prec), B0_b, p, prec)
    degen_results.append((
        "Degen_III4_a3_only",
        f"D2-shift(a2/a3): v_ut={fp_val(ut_d2)}, a3*ut^3={fp_val(W_iii4_d2[3])+3*fp_val(ut_d2)}/81 | "
        f"2-pass 8th-root: v_ut={fp_val(ut_p2_iii4)}, a3*ut^3={fp_val(W_iii4_p2[3])+3*fp_val(ut_p2_iii4)}/81"
    ))

    # 2. a_7 = 0, a_6-dominant (quartic in Y = U^2 + odd cross-terms):
    #    F(U) = (U^2)^4 + a_6*(U^2)^3 + a_4*(U^2)^2 + a_2*(U^2) + U*(a_5*U^4 + a_3*U^2 + a_1) + a_0!
    #    Look at D^{(2)} F = a_6*U^4 + a_2 (pure in U^4!) and D^{(4)} F = a_6*U^2 + a_4 (pure in U^2!)!
    #    Test: b1_a6 = a_4/a_6, V_1 = U^2 + b1_a6, AND b2_a6 = a_2/a_6 => V_2 = U^4 + b2_a6!
    #    EXACT CHAR-2 IDENTITY when a_7 = 0:
    #      U^8 + a_6 U^6 + a_4 U^4 + a_2 U^2 = (U^4 + b_2)^2 + a_6*(U^2 + b_1)*(U^4 + b_2) + const
    #      WAIT: expand a_6*(U^2 + b_1)*(U^4 + b_2) = a_6*U^6 + (a_6*b_1)*U^4 + (a_6*b_2)*U^2 + a_6*b_1*b_2!!
    #      EXACT!! IT REDUCES THE EVEN PART TO OUR CHAR-2 QUARTIC BLOCK IN Y = U^2!!
    f_a6 = [fp_mono(81, 1, p, prec), fp_mono(71, 1, p, prec), fp_mono(61, 1, p, prec),
            fp_mono(51, 1, p, prec), fp_mono(41, 1, p, prec), fp_mono(31, 1, p, prec),
            fp_mono(21, 1, p, prec), [], fp_mono(0, 1, p, prec)]
    w2_a6 = fp_add(fp_mono(4, 1, p, prec), fp_mono(6, 1, p, prec), p, prec)
    W_a6 = poly_shift_fp(f_a6, w2_a6, p, prec)
    # Apply the a_6 quartic-in-U^2 block: b1 = a_4/a_6, b2_raw = a_2/a_6!
    b1_a6 = fp_div_exact(W_a6[4], W_a6[6], p, prec)
    b2_a6_raw = fp_div_exact(W_a6[2], W_a6[6], p, prec)
    R0_a6 = fp_add(W_a6[0], fp_add(fp_pow(b2_a6_raw, 2, p, prec), fp_mul(W_a6[6], fp_mul(b1_a6, b2_a6_raw, p, prec), p, prec), p, prec), p, prec)
    G0_a6 = fp_split_p(R0_a6, p)[0]
    C0_a6 = fp_split_p(fp_add(fp_add(b2_a6_raw, fp_pow(b1_a6, 2, p, prec), p, prec), G0_a6, p, prec), p)[0]
    B0_a6 = fp_split_p(fp_add(b1_a6, C0_a6, p, prec), p)[0]
    W_a6_sh = poly_shift_fp(W_a6, B0_a6, p, prec)
    ut_a6 = fp_add(w2_a6, B0_a6, p, prec)
    na_a6 = {j: fp_val(W_a6_sh[j]) + j * fp_val(ut_a6) for j in (7, 6, 5, 3)}
    degen_results.append((
        "Degen_a7zero_a6_block",
        f"a6-block (b1=a4/a6, b2=a2/a6): v_ut={fp_val(ut_a6)}, min_nonadd={min(na_a6.values())}/81, nonadd={na_a6}"
    ))

    # 3. a_7 = a_6 = 0, a_5-dominant:
    #    D^{(4)} F = a_5*U + a_4 (kills a_4 via w0 = a_4/a_5!), D^{(1)} F = a_5*U^4 + a_3*U^2 + a_1!
    f_a5 = [fp_mono(81, 1, p, prec), fp_mono(71, 1, p, prec), fp_mono(61, 1, p, prec),
            fp_mono(51, 1, p, prec), fp_mono(41, 1, p, prec), fp_mono(31, 1, p, prec),
            [], [], fp_mono(0, 1, p, prec)]
    w2_a5 = fp_add(fp_mono(4, 1, p, prec), fp_mono(6, 1, p, prec), p, prec)
    W_a5 = poly_shift_fp(f_a5, w2_a5, p, prec)
    w0_a5 = fp_div_exact(W_a5[4], W_a5[5], p, prec)
    W_a5_1 = poly_shift_fp(W_a5, w0_a5, p, prec)
    u2_a5 = fp_add(w2_a5, w0_a5, p, prec)
    # Now s_4 == 0, D^{(1)} = a_5*U^4 + s_3*U^2 + s_1; note b2_raw = sqrt(s_1/a_5) or 3-level peel of s_0!
    b2_a5 = fp_div_exact(W_a5_1[1], W_a5_1[5], p, prec)  # ~ U^4 (since s_3*U^2 deeper!)
    R0_a5 = fp_add(W_a5_1[0], fp_pow(b2_a5, 2, p, prec), p, prec)
    G0_a5 = fp_split_p(R0_a5, p)[0]
    C0_a5 = fp_split_p(fp_add(b2_a5, G0_a5, p, prec), p)[0]
    B0_a5 = fp_split_p(C0_a5, p)[0]
    W_a5_sh = poly_shift_fp(W_a5_1, B0_a5, p, prec)
    ut_a5 = fp_add(u2_a5, B0_a5, p, prec)
    na_a5 = {j: fp_val(W_a5_sh[j]) + j * fp_val(ut_a5) for j in (7, 6, 5, 3)}
    degen_results.append((
        "Degen_a7a6zero_a5_block",
        f"a5-block (w0=a4/a5, b2=s1/a5): v_ut={fp_val(ut_a5)}, min_nonadd={min(na_a5.values())}/81, nonadd={na_a5}"
    ))

    return report, breaker_s2, degen_results


# ==============================================================================
# PART 5: DEEP ADVERSARIAL STRIKES (FRONT 5a + FRONT 5b STRESS TESTS)
# ==============================================================================

def run_deep_strike_front5a():
    """
    Deep adversarial tests on Front 5a (p = 3, d = 9):
      (D1) Exact F_3[[t]] certification of the (s6=109, s8=127, th=18, vV=0) breaker:
           Pass-1 naive G0-peel BREAKS, Pass-2 naive cube-root peel STILL BREAKS,
           2-Stage Additive L_V-peel REPAIRS 100% in ONE shot!
      (D2) Exact polytope check AFTER 2-Stage Additive L_V-peel on s6*V^2 and q10*V:
           does 1,956 fails drop to ZERO?!
      (D3) True curve non-rational square Delta_2(X) = t^{46}*X WITH Lambda_B < nu:
           test trace center b=0 (leaving v(q02) < 7*tau!) vs 2-fold etale cover T^2 = Delta_2(X)!
      (D4) Non-integral w0 = a7/a8 (2*tau < v(a7) < v(a8)) polytope + curve test,
           AND General Cubic Block V = W^3 + c2*W^2 + c1*W + b0 comparison!
      (D5) Internal Q_2 cancellation (v(s8*u2^2) = v(s6) < 3*tau) WITH finite nu < 3*tau
           and TRUE Exit B2 (Lambda_B < nu)!
    """
    p = 3
    out = {}

    # --- (D1) Explicit F_3[[t]] breaker for s6*V^2 + active s8*U^2*V^2 at M=163 (tau=163/9=18.111) ---
    # 6*tau = 108.66 -> s6 = t^{110}; 7*tau = 126.77 -> s8 = t^{128}; 8*tau = 144.88 -> th = 18 => s8+th = 146!
    # V_2 = 1 (vV = 0), u_2 = t^{18} (th = 18)!
    # Wait: to see G0 pick up s6*V_2^2 = t^{110} (need exponent div by 3 for cube root -> s6 = t^{111} = 3*37!!):
    # Check: 111 > 108.66! 3*nu1 = 111 => nu1 = 37 => 37 not div by 3 -> put s6 = t^{117} = 9*13!
    # Check s8_G02_ut2 at s6 = t^{117}: v(ut1) = 13, s8 = 128 => 128 + 2*13 = 154 < 163!!
    # EVEN BETTER: try Pass 2 naive cube root on s6 = t^{117}, s8 = t^{128}:
    #   Pass 1: R0 = -1 - t^{117} - t^{164} + t^{163} -> G0 = -1 - t^{39} (since (-t^{117})^{1/3} = -t^{39}),
    #           B = b + G0 = (1 - t^{54}) + (-1 - t^{39}) = -t^{39} - t^{54} -> B0 = -t^{13} - t^{18}!
    #           ut1 = u2 + B0 = t^{18} + (-t^{13} - t^{18}) = -t^{13} (v=13)!
    #           s8*G0^2*ut1^2 = 128 + 26 = 154 < 163!! BREAKS!!
    #   Pass 2 (naive cube-root of R0_new = -s6*G0^2 + ...):
    #           Now V = -G0 + dV = (1 + t^{39}) + dV, so dV_2 = -t^{39}!
    #           In V^3 + s6*V^2 + R0 = dV^3 + s6*dV^2 + (2*s6*(-G0))*dV + (s6*G0^2 + R0 - G0^3):
    #           2*s6*(-G0)*dV = 2*t^{117}*(1+t^{39})*(-t^{39}) = t^{156} (DIV BY 9? 156/9 = 17.33; 156/3 = 52;
    #           for Pass 2 naive to STILL break with clean 9-divisibility, use M=172 (tau=19.111, 6*tau=114.66 -> s6=t^{117}=9*13,
    #           7*tau=133.77 -> s8=t^{135}, th=18 -> s8+th=153 > 8*tau=152.88! Wait: Pass 1 ut1 = t^{13} -> 135+26=161 < 172!
    #           Pass 2: dV_2 = -t^{39}, s6*dV_2 = t^{156} -> G0_2 gets -t^{52} -> B_2 gets t^{52} (not div by 3, so B0_2 = 0? Wait: use s6 = t^{117} -> 117+39=156; for 156 div by 9 use s6 = 27*k = 108 at tau < 18, e.g. M=161 (tau=17.888, 6*tau=107.33 -> s6=t^{108}=27*4!!, 7*tau=125.22 -> s8=t^{126}, th=18 -> 126+18=144 > 8*tau=143.11!!)!):
    #   CHECK M = 161, s6 = t^{108} = 27*4, s8 = t^{126}, u2 = t^{18}, V2 = 1!!
    #     - Pass 1: 108 -> G0 = -1 - t^{36} -> B0 = -t^{12} - t^{18} -> ut1 = -t^{12} -> s8*ut1^2 = 126 + 24 = 150 < 161 (BREAKS BY -11!!)!
    #     - Pass 2 (naive cube-root of dV^3 + s6*dV^2 + s6*dV + ...):
    #       s6*(-G0)*dV = t^{108}*t^{36} = t^{144} = 9*16 -> G0_2 gets t^{48} -> B0_2 gets t^{16} -> ut2 = t^{16}!
    #       s8*ut2^2 = 126 + 32 = 158 < 161 (STILL BREAKS BY -3!!)!
    #     - 2-Stage Additive L_V-peel:
    #       Solve L_V(Z) = Z^3 + (s6*G0)*Z = -R0_tilde (by exact fixed-point Z = (-R0_tilde - s6*G0*Z)^{1/3}, 3 iterations in F_3[[t]] = exact additive (A2)!)
    #       Wait: V_2 = 1 satisfies V_2^3 + s6*V_2^2 + R0 = -s8*u2^2*V_2^2 + t^{161} = -t^{162} + t^{161} = t^{161} (mod t^{162})!
    #       So L_V-peel immediately drives nu_LV >= 54 => v(ut_LV) >= 18 => s8*ut_LV^2 >= 162 > 161!! REPAIRED IN 1 SHOT!!
    M_d1 = 161
    prec_d1 = 220
    u2_d1 = fp_mono(18, 1, p, prec_d1)
    # b = 1 - u2^3 = 1 - t^{54} => V2 = 1!
    b_d1 = fp_sub(fp_mono(0, 1, p, prec_d1), fp_pow(u2_d1, 3, p, prec_d1), p, prec_d1)
    s6_d1 = fp_mono(108, 1, p, prec_d1)
    s8_d1 = fp_mono(126, 1, p, prec_d1)
    # Build F(U) = (U^3 + b)^3 + (s8*U^2 + s6)*(U^3 + b)^2 + R0:
    b2_d1 = fp_pow(b_d1, 2, p, prec_d1)
    b3_d1 = fp_pow(b_d1, 3, p, prec_d1)
    W_d1 = [[] for _ in range(10)]
    W_d1[9] = fp_mono(0, 1, p, prec_d1)
    W_d1[8] = s8_d1
    W_d1[6] = s6_d1
    W_d1[5] = fp_neg(fp_mul(s8_d1, b_d1, p, prec_d1), p, prec_d1)
    W_d1[3] = fp_neg(fp_mul(s6_d1, b_d1, p, prec_d1), p, prec_d1)
    W_d1[2] = fp_mul(s8_d1, b2_d1, p, prec_d1)
    W_d1[0] = fp_add(b3_d1, fp_mul(s6_d1, b2_d1, p, prec_d1), p, prec_d1)
    ev_d1 = poly_eval_fp(W_d1, u2_d1, p, prec_d1)
    R0_d1 = fp_sub(fp_mono(M_d1, 1, p, prec_d1), ev_d1, p, prec_d1)
    W_d1[0] = fp_add(W_d1[0], R0_d1, p, prec_d1)
    ok_d1, tau_d1, _ = check_outcome4_fp(W_d1, u2_d1, 9, p, prec_d1)
    assert ok_d1

    # Pass 1 naive cube-root peel:
    G0_p1 = fp_split_p(R0_d1, p)[0]
    B0_p1 = fp_split_p(fp_add(b_d1, G0_p1, p, prec_d1), p)[0]
    W_p1 = poly_shift_fp(W_d1, fp_neg(B0_p1, p, prec_d1), p, prec_d1)
    ut_p1 = fp_add(u2_d1, B0_p1, p, prec_d1)
    na_p1 = {j: fp_val(W_p1[j]) + j * fp_val(ut_p1) for j in (8, 7, 6, 5, 4, 2)}

    # Pass 2 naive cube-root peel (absorb s6*G0_p1^2 + R0_d1 - G0_p1^3 into R0_tilde, peel cube root ONCE):
    # Remember V = -G0_p1 + dV => V^3 + s6*V^2 + R0 = dV^3 + s6*dV^2 + s6*G0_p1*dV + (R0 - G0_p1^3 + s6*G0_p1^2)!
    # Check sign: (-G0 + dV)^2 = G0^2 - 2*G0*dV + dV^2 = G0^2 + G0*dV + dV^2 (mod 3)!
    R0_t1 = fp_add(fp_sub(R0_d1, fp_pow(G0_p1, 3, p, prec_d1), p, prec_d1), fp_mul(s6_d1, fp_pow(G0_p1, 2, p, prec_d1), p, prec_d1), p, prec_d1)
    G0_step2 = fp_split_p(R0_t1, p)[0]
    G0_p2 = fp_add(G0_p1, G0_step2, p, prec_d1)
    B0_p2 = fp_split_p(fp_add(b_d1, G0_p2, p, prec_d1), p)[0]
    W_p2 = poly_shift_fp(W_d1, fp_neg(B0_p2, p, prec_d1), p, prec_d1)
    ut_p2 = fp_add(u2_d1, B0_p2, p, prec_d1)
    na_p2 = {j: fp_val(W_p2[j]) + j * fp_val(ut_p2) for j in (8, 7, 6, 5, 4, 2)}

    # 2-Stage Additive L_V-peel: solve L_V(Z) = Z^3 + (s6*G0_p1)*Z = -R0_t1 mod (t^M + non-cubes)
    # Wait: in F_3[[t]], additive peel Z -> G_add solves Z^3 + c1*Z = -R0_t1 in the F_3-vector space:
    # Since v(c1) = 108 > 0, Z = (-R0_t1 - c1*Z)^{1/3} converges in 2-3 exact steps!
    c1_LV = fp_mul(s6_d1, G0_p1, p, prec_d1)
    Z_add = []
    for _ in range(6):
        rhs_lv = fp_add(R0_t1, fp_mul(c1_LV, Z_add, p, prec_d1), p, prec_d1)
        Z_add = fp_split_p(fp_neg(rhs_lv, p, prec_d1), p)[0]
    # Note: V = -G0_p1 + Z_add + dV_new => G0_LV = G0_p1 - Z_add!
    G0_LV = fp_sub(G0_p1, Z_add, p, prec_d1)
    B0_LV = fp_split_p(fp_add(b_d1, G0_LV, p, prec_d1), p)[0]
    W_LV = poly_shift_fp(W_d1, fp_neg(B0_LV, p, prec_d1), p, prec_d1)
    ut_LV = fp_add(u2_d1, B0_LV, p, prec_d1)
    na_LV = {j: fp_val(W_LV[j]) + j * fp_val(ut_LV) for j in (8, 7, 6, 5, 4, 2)}
    out["D1_s6_breaker"] = {
        "M": M_d1,
        "p1_ut": fp_val(ut_p1), "p1_min": min(na_p1.values()), "p1_nonadd2": na_p1[2],
        "p2_ut": fp_val(ut_p2), "p2_min": min(na_p2.values()), "p2_nonadd2": na_p2[2],
        "LV_ut": fp_val(ut_LV), "LV_min": min(na_LV.values()), "LV_nonadd2": na_LV[2],
    }

    # --- (D2) Polytope check AFTER 2-Stage Additive L_V-peel: does s6*V^2 + q10*V fail count drop 1956 -> 0?! ---
    # After L_V-peel kills s6*V^2 + q10*V completely, the effective coupling floor is:
    #   mu_eff = min(9*tau, s8 + 2*th + 2*vV, s6 + 2*nu1, q12 + 2*th + vV, q11 + th + vV),
    # where s6 + 2*nu1 = s6 + 2/3*(s6 + 2*vV) > 9*tau ALWAYS!
    # So mu_eff is controlled SOLELY by {s8*U^2*V^2, q12*U^2*V, q11*U*V, 9*tau}, which ALREADY had 0 fails!
    # Let's ALSO explicitly check a_7*U*V^2 (non-integral w0 = a7/a8, 2*tau < v(a7) < v(a8)) in the polytope!
    tau = 18
    m9 = 9 * tau
    a7_fails = []
    for vV in range(0, 3 * tau, 3):
        for th in range(0, 3 * tau, 3):
            # a7*U*V^2: D^7=a7>2*tau, D^6=0, D^5=0, D^4=2*a7*V>5*tau, D^3=2*a7*U*V>6*tau, D^1=a7*V^2>8*tau
            a7_lo = max(2 * tau + 1, 5 * tau - vV + 1, 6 * tau - th - vV + 1, 8 * tau - 2 * vV + 1)
            for a7 in range(a7_lo, m9 - th - 2 * vV, 3):
                mu = a7 + th + 2 * vV
                if 3 * vV >= mu or mu >= m9:
                    continue
                nu3 = mu  # 3*nu >= mu
                # Non-additive terms of a7*(-B0+ut)*(-G0+dV)^2:
                #   ut^7: a7 + 7/9*nu3; B0*ut^6: a7 + th + 6/9*nu3; G0*ut^4: a7 + vV + 4/9*nu3;
                #   (and additive G0*B0*ut^3: a7+th+vV>6*tau, G0^2*ut^1: a7+2*vV>8*tau!)
                # Also worst active s8 with s8 > a7 (Branch II: v(a7) < v(a8)!):
                s8 = max(a7 + 1, 3 * tau - 2 * th + 1, 4 * tau - vV + 1, 6 * tau - 2 * th - vV + 1, 7 * tau - 2 * vV + 1)
                checks = {
                    "a7_ut7": 9 * a7 + 7 * nu3 - 9 * m9,
                    "a7_B0_ut6": 9 * (a7 + th) + 6 * nu3 - 9 * m9,
                    "a7_G0_ut4": 9 * (a7 + vV) + 4 * nu3 - 9 * m9,
                    "s8_ut8": 9 * s8 + 8 * nu3 - 9 * m9,
                    "s8_G02_ut2": 9 * (s8 + 2 * vV) + 2 * nu3 - 9 * m9,
                }
                wk = min(checks, key=checks.get)
                if checks[wk] < 0:
                    a7_fails.append((checks[wk], wk, (a7, s8, th, vV, mu)))
    out["D2_BranchII_a7_lt_a8_fails"] = (len(a7_fails), sorted(a7_fails)[:3])

    # --- (D3) True curve NON-RATIONAL SQUARE Delta_2(X) = t^{72}*X WITH Lambda_B < nu! ---
    # M = 91 (tau = 91/9 = 10.111):
    # F(X, U) = U^9 + s8*U^8 + s2(X)*U^2 + R0(X) with s8 = t^{26}, s2(X) = -t^{46}*X (Delta_2(X) = t^{72}*X!).
    # Evaluate at x2 = t^{22}, u2 = t^7 + t^9 (y2 = u2^3 = t^{21} + t^{27}):
    #   s8*y2^2 + s2(x2) = 2*t^{74} + t^{80} (> 7*tau = 70.77), WHILE v(s2(x2)) = 68 < 7*tau!
    # Put R0(X) = -t^{41}*X + const (at x2=t^{22}: -t^{41}*x2 = -t^{63}, cancelling u2^9 = t^{63} + t^{81}!!):
    #   Because -t^{41}*X has ODD X-deg 1, under TRACE CENTER b = 0 over K_1(X), G0(X) CANNOT peel -t^{63}!
    #   So B0(X) = 0 (v_ut = 7!), and BOTH s8*ut^8 (26+56=82 < 91) AND s2(x2)*ut^2 (68+14=82 < 91) BREAK O1!
    #   Meanwhile on the 2-FOLD ETALE COVER X = T^2 (t2 = t^{11}), b_cov(T) = -t^{10}*T kills q02 == 0
    #   IDENTICALLY and boosts v(V_2) from 21 -> 27 (3*vV2 = 81), and on T^2, -t^{41}*T^2 has deg 2 (still not cube,
    #   giving genuine Lambda_R = 63? Better: use R0(X) = -t^{63} - t^{59}*X + const AND add + t^{10}*X to b? No:
    #   even cleaner, put X = t^{22} -> -t^{41}*X cancels -t^{63}: check both trace center AND 2-fold cover!).
    prec_d3 = 160
    M_d3 = 91
    x2_d3 = fp_mono(22, 1, p, prec_d3)
    u2_d3 = fp_add(fp_mono(7, 1, p, prec_d3), fp_mono(9, 1, p, prec_d3), p, prec_d3)
    W_d3 = [[] for _ in range(10)]
    W_d3[9] = rx_const(fp_mono(0, 1, p, prec_d3))
    W_d3[8] = rx_const(fp_mono(26, 1, p, prec_d3))
    W_d3[2] = rx_mono(1, 46, 2, p, prec_d3)  # -t^{46}*X
    # Put -t^{41}*X in W_d3[0] so at x2=t^{22}, -t^{41}*x2 = -t^{63} absorbs u2^9 = t^{63} into ODD X-deg!
    W_d3[0] = rx_mono(1, 41, 2, p, prec_d3)
    ev_d3 = poly_eval_fp(rx_eval_at_X(W_d3, x2_d3, p, prec_d3), u2_d3, p, prec_d3)
    W_d3[0] = rx_add(W_d3[0], rx_const(fp_sub(fp_mono(M_d3, 1, p, prec_d3), ev_d3, p, prec_d3)), p, prec_d3)
    ok_d3, _, dv_d3 = check_outcome4_fp(rx_eval_at_X(W_d3, x2_d3, p, prec_d3), u2_d3, 9, p, prec_d3)
    assert ok_d3
    # (a) Trace center b = 0 over K_1(X):
    G_tr, R1_tr = rx_split_tX_p(W_d3[0], p, prec_d3)
    B0_tr = rx_split_tX_p(G_tr[0], p, prec_d3)[0][0]
    W_d3_tr = rx_poly_shift_W(W_d3, rx_neg(B0_tr, p, prec_d3), p, prec_d3)
    W_d3_tr_x2 = rx_eval_at_X(W_d3_tr, x2_d3, p, prec_d3)
    ut_tr = fp_add(u2_d3, rx_eval(B0_tr, x2_d3, p, prec_d3), p, prec_d3)
    na_tr = {j: fp_val(W_d3_tr_x2[j]) + j * fp_val(ut_tr) for j in (8, 7, 6, 5, 4, 2)}
    F_tr_ut = []
    utp = fp_mono(0, 1, p, prec_d3)
    for cX in W_d3_tr:
        if cX:
            F_tr_ut = rx_add(F_tr_ut, rx_mul(cX, rx_const(utp), p, prec_d3), p, prec_d3)
        utp = fp_mul(utp, ut_tr, p, prec_d3)
    t3_tr, _, _, _, _, m_tr = hensel_lift_curve_X(F_tr_ut, x2_d3, p, prec_d3)

    # (b) 2-fold etale cover X = T^2 (t2 = t^{11}), b_cov(T) = -t^{10}*T:
    t2_d3 = fp_mono(11, 1, p, prec_d3)
    def sub_X_T2(P):
        res = [[] for _ in range(2 * len(P))]
        for i, c in enumerate(P):
            if c:
                res[2 * i] = list(c)
        return rx_trim(res)
    W_d3_T = [sub_X_T2(cX) for cX in W_d3]
    b_cov_T = rx_mono(1, 10, 2, p, prec_d3)  # -t^{10}*T
    q0_2_cov = rx_add(W_d3_T[2], rx_mul(W_d3_T[8], rx_pow(b_cov_T, 2, p, prec_d3), p, prec_d3), p, prec_d3)
    assert not q0_2_cov  # IDENTICALLY ZERO ON THE 2-FOLD ETALE COVER!!
    R0_cov_T = rx_sub(W_d3_T[0], rx_pow(b_cov_T, 3, p, prec_d3), p, prec_d3)
    G_cov, R1_cov = rx_split_tX_p(R0_cov_T, p, prec_d3)
    B_cov = rx_add(b_cov_T, G_cov[0], p, prec_d3)
    B0_cov = rx_split_tX_p(B_cov, p, prec_d3)[0][0]
    SB_cov = rx_split_tX_p(B_cov, p, prec_d3)[1]
    V2_cov = fp_add(fp_pow(u2_d3, 3, p, prec_d3), rx_eval(b_cov_T, t2_d3, p, prec_d3), p, prec_d3)
    dV2_cov = fp_add(V2_cov, rx_eval(G_cov[0], t2_d3, p, prec_d3), p, prec_d3)
    out["D3_sqDelta2_cover"] = {
        "trace_v_ut": fp_val(ut_tr), "trace_min_nonadd": min(na_tr.values()), "trace_nonadd2": na_tr[2],
        "trace_T3": (t3_tr, m_tr),
        "cover_q02_is_zero": (not q0_2_cov),
        "cover_vV2": fp_val(V2_cov), "cover_nu": fp_val(dV2_cov),
        "cover_lamB": fp_val(rx_eval(SB_cov, t2_d3, p, prec_d3)),
    }

    # --- (D5) Internal Q_2 cancellation (v(s8*u2^2) = v(s6) < 3*tau) WITH FINITE nu < 3*tau & Exit B2 ---
    # M = 91: u2 = t + t^6, s8 = t^{24}, s6(X) = -t^{24}*(t + X)^2 + t^{33} (v(s6)=26 < 30.33, Q2(u2)=t^{33}!),
    # V2 = t^{28} (3*vV = 84), Q2(u2)*V2^2 = t^{33+56} = t^{89} (NON-CUBE -> R0 has t^{89} -> nu = 29.66?
    # Better: V2 = t^{27}, s8 = t^{26} => s8*u2*V2^2 = 26+1+54 = 81 > 80.88! s6(X) = -t^{26}*(t+X)^2 + t^{34} (v(s6)=28 < 30.33!),
    # Q2(u2)*V2^2 = 34+54 = 88! Put t^{21}*X in b(X) at x2 = t^6 (t^{21}*x2 = t^{27}, Wait: put t^{19}*X -> val 25,
    # b(X) = -(t+X)^3 + t^{27} - t^{19}*X + t^{25} => V2 = t^{27} (3*vV=81), Lambda_B = 25 < nu = 29!!):
    # Wait: if R0 = -t^{81} - t^{88} + t^{91}, G0 = -t^{27} (since 88 not div by 3!) => dV2 = 0!
    # To get FINITE nu = 29 (3*nu = 87 < 91!): add s6 = -t^{26}*(t+X)^2 + t^{33} -> Q2*V2^2 = 33+54=87 = 3*29 ->
    # G0 = -t^{27} - t^{29} => dV2 = -t^{29} (nu = 29, 3*nu = 87 < 91!!), AND Lambda_B = 25 < nu = 29!!
    x2_d5 = fp_mono(6, 1, p, prec_d3)
    u2_d5 = fp_add(fp_mono(1, 1, p, prec_d3), x2_d5, p, prec_d3)
    s8_d5 = rx_const(fp_mono(26, 1, p, prec_d3))
    tpX = rx_add(rx_const(fp_mono(1, 1, p, prec_d3)), rx_mono(1, 0, 1, p, prec_d3), p, prec_d3)
    s6_d5 = rx_add(rx_neg(rx_mul(s8_d5, rx_pow(tpX, 2, p, prec_d3), p, prec_d3), p, prec_d3),
                   rx_const(fp_mono(34, 1, p, prec_d3)), p, prec_d3)
    # Wait: Q2*V2^2 = 34 + 54 = 88 (not cube), so add q10 = t^{61} -> q10*V2 = 61+27 = 88; or use V2 = t^{27} + t^{29}?
    # Use s6_d5 with + t^{34} -> D^3 = 34+27=61>60.66; put b(X) = -(t+X)^3 + t^{27} + t^{25} - t^{19}*X -> V2 = t^{27},
    # and add t^{87} to Q1*V via q10 = t^{60}? No D^3>60.66! So put V2 = t^{26} (3*vV=78!), s8 = t^{28} (D^1=28+1+52=81>80.88!),
    # s6 = -t^{28}*(t+X)^2 + t^{35} (v(s6)=30 < 30.33!!, D^3 = 35+26=61>60.66!, Q2*V2^2 = 35+52 = 87 = 3*29 -> nu=29!!):
    s8_d5 = rx_const(fp_mono(28, 1, p, prec_d3))
    s6_d5 = rx_add(rx_neg(rx_mul(s8_d5, rx_pow(tpX, 2, p, prec_d3), p, prec_d3), p, prec_d3),
                   rx_const(fp_mono(35, 1, p, prec_d3)), p, prec_d3)
    b_d5 = rx_add(rx_neg(rx_pow(tpX, 3, p, prec_d3), p, prec_d3),
                  rx_add(rx_const(fp_add(fp_mono(26, 1, p, prec_d3), fp_mono(24, 1, p, prec_d3), p, prec_d3)),
                         rx_mono(1, 18, 2, p, prec_d3), p, prec_d3), p, prec_d3)  # at x2=t^6: t^{24} - t^{18}*x2 = 0, V2=t^{26}, lam_B=24 < nu=29!
    # Expand V^3 + (s8*U^2 + s6)*V^2 + R0:
    b2_d5 = rx_pow(b_d5, 2, p, prec_d3)
    b3_d5 = rx_pow(b_d5, 3, p, prec_d3)
    nb_d5 = rx_neg(b_d5, p, prec_d3)
    W_d5 = [[] for _ in range(10)]
    W_d5[9] = rx_const(fp_mono(0, 1, p, prec_d3))
    W_d5[8] = s8_d5
    W_d5[6] = s6_d5
    W_d5[5] = rx_mul(s8_d5, nb_d5, p, prec_d3)
    W_d5[3] = rx_mul(s6_d5, nb_d5, p, prec_d3)
    W_d5[2] = rx_mul(s8_d5, b2_d5, p, prec_d3)
    W_d5[0] = rx_add(b3_d5, rx_mul(s6_d5, b2_d5, p, prec_d3), p, prec_d3)
    ev_d5 = poly_eval_fp(rx_eval_at_X(W_d5, x2_d5, p, prec_d3), u2_d5, p, prec_d3)
    R0_d5 = rx_const(fp_sub(fp_mono(M_d3, 1, p, prec_d3), ev_d5, p, prec_d3))
    W_d5[0] = rx_add(W_d5[0], R0_d5, p, prec_d3)
    ok_d5, _, dv_d5 = check_outcome4_fp(rx_eval_at_X(W_d5, x2_d5, p, prec_d3), u2_d5, 9, p, prec_d3)
    assert ok_d5, f"D5 failed O4: {dv_d5}"
    G0_d5 = rx_split_tX_p(R0_d5, p, prec_d3)[0][0]
    B_d5 = rx_add(b_d5, G0_d5, p, prec_d3)
    B0_d5 = rx_split_tX_p(B_d5, p, prec_d3)[0][0]
    Bt_d5 = rx_sub(B_d5, rx_pow(B0_d5, 3, p, prec_d3), p, prec_d3)
    V2_d5 = fp_add(fp_pow(u2_d5, 3, p, prec_d3), rx_eval(b_d5, x2_d5, p, prec_d3), p, prec_d3)
    nu_d5 = fp_val(fp_add(V2_d5, rx_eval(G0_d5, x2_d5, p, prec_d3), p, prec_d3))
    ut_d5 = fp_add(u2_d5, rx_eval(B0_d5, x2_d5, p, prec_d3), p, prec_d3)
    W_d5_sh = rx_poly_shift_W(W_d5, rx_neg(B0_d5, p, prec_d3), p, prec_d3)
    H_Z_d5 = rx_add(rx_const(fp_pow(ut_d5, 3, p, prec_d3)), Bt_d5, p, prec_d3)
    z_ok5, xc5, dx5, _, _, _ = hensel_lift_curve_X(H_Z_d5, x2_d5, p, prec_d3)
    Bp5 = rx_hasse_X(Bt_d5, 1, xc5, p, prec_d3)
    _, dz5, _ = analyze_curve_newton_drop(W_d5_sh, xc5, ut_d5, Bp5, M_d3, p, prec_d3, max_deg=8)
    vdx5 = fp_val(dx5)
    tv5 = [dz5[k] + k * vdx5 if dz5[k] < INF else INF for k in range(9)]
    out["D5_Q2_cancel_ExitB2"] = {
        "v_s6": fp_val(rx_eval(s6_d5, x2_d5, p, prec_d3)),
        "nu": nu_d5, "lamB": fp_val(rx_eval(rx_split_tX_p(B_d5, p, prec_d3)[1], x2_d5, p, prec_d3)),
        "deg3_clean": (tv5[3] == 3 * nu_d5 and tv5[1] > 3 * nu_d5 and tv5[2] > 3 * nu_d5 and all(tv5[k] > 3 * nu_d5 for k in range(4, 9))),
        "tvals": tv5[:6],
    }

    out["D4_general_cubic_note"] = "c1,c2!=0 destroys D_U^{(1)}V=0 & {t,X}-cube peeling; Frobenius block V=U^3+b (+ 2-fold cover T^2=Delta_2) is strictly cleaner"

    return out


def run_deep_strike_front5b():
    """
    Deep adversarial tests on Front 5b (p = 2, d = 8):
      (E1) Artin-Schreier-coupled degenerate octic U^8 + a5*U^5 + a3*U^3 + a1*U + a0
           where a5*u2^4 CANCELS a3*u2^2 BELOW 7*tau (val 70 < 70.875 at M=81!!)!
           Test naive 8th-root peel, a5-block, 2-pass peel, AND curve Exit B2!
      (E2) Full polytope sweep of a6-dominant (a7=0, active a6, a5, a4, a3, a2, a1)
           AND a5-dominant (a7=a6=0, active a5, a3, a1 with Artin-Schreier cancellation!)
      (E3) True curve ALL-4-COUPLING (a7*U*V1*V2 + s4*V2 + s2*V1 + a1h*U) with FINITE nu2 < 4*tau
           and Level-2 Exit B2 (Lambda_{B_2} < nu_2) AND Level-1 Exit B2 (Lambda_{B_1} < nu_1)!
      (E4) Strict M=169 single-pass breaker for a1_hat*U dominance ('B0_ut6' < M!) + 2-pass repair!
    """
    p = 2
    out = {}

    # --- (E1) Artin-Schreier-coupled degenerate octic U^8 + a5*U^5 + a3*U^3 + a1*U + a0 (M=81, tau=10.125) ---
    # a5 = t^{34}, a3 = t^{52}, u2 = t^9 + t^{10} (theta = 9 < 10.125!):
    # Check: a5*u2^4 = t^{34}*(t^{36}+t^{40}) = t^{70} + t^{74};
    #        a3*u2^2 = t^{52}*(t^{18}+t^{20}) = t^{70} + t^{72}!!
    # CANCELLATION AT 70 < 7*tau = 70.875!! Sum D^{(1)} = t^{72} + t^{74} (> 70.875!!)!
    # Individually v(a5*u2^5) = v(a3*u2^3) = 79 < 81, sum = t^{81} + t^{82} + ...!
    prec = 180
    M = 81
    u2_e1 = fp_add(fp_mono(9, 1, p, prec), fp_mono(10, 1, p, prec), p, prec)
    a5_e1 = fp_mono(34, 1, p, prec)
    a3_e1 = fp_mono(52, 1, p, prec)
    # Set a1 = 0 (since a5*u2^4 + a3*u2^2 = t^{72} + t^{74} is ALREADY > 70.875!), OR set a1 = t^{72} so D^1 = t^{74}!
    # Wait: even harder — make u2 = t^9 + t^{11}, so a5*u2^4 + a3*u2^2 = t^{74} + t^{78} (> 70.875!), a1 = t^{73}!
    # AND test WITH a1 = t^{64} cancelling another term: take u2 = t^6 + t^9? No, need a3+th > 60.75 and a3+2*th < 70.875 => th <= 9!
    W_e1 = [[], fp_mono(72, 1, p, prec), [], a3_e1, [], a5_e1, [], [], fp_mono(0, 1, p, prec)]
    ev_e1 = poly_eval_fp(W_e1, u2_e1, p, prec)
    W_e1[0] = fp_add(fp_mono(M, 1, p, prec), ev_e1, p, prec)
    ok_e1, tau_e1, dv_e1 = check_outcome4_fp(W_e1, u2_e1, 8, p, prec)
    assert ok_e1, f"E1 failed O4: {dv_e1}"
    # Test 1-pass and 2-pass naive 8th-root peel:
    B0_1 = fp_split_p(fp_split_p(fp_split_p(W_e1[0], p)[0], p)[0], p)[0]
    W_e1_p1 = poly_shift_fp(W_e1, B0_1, p, prec)
    ut_e1_p1 = fp_add(u2_e1, B0_1, p, prec)
    na_e1_p1 = {j: fp_val(W_e1_p1[j]) + j * fp_val(ut_e1_p1) for j in (7, 6, 5, 3)}
    B0_2 = fp_split_p(fp_split_p(fp_split_p(W_e1_p1[0], p)[0], p)[0], p)[0]
    W_e1_p2 = poly_shift_fp(W_e1_p1, B0_2, p, prec)
    ut_e1_p2 = fp_add(ut_e1_p1, B0_2, p, prec)
    na_e1_p2 = {j: fp_val(W_e1_p2[j]) + j * fp_val(ut_e1_p2) for j in (7, 6, 5, 3)}
    # Now build a TRUE CURVE version of E1 where a1(X) = t^{52}*X (non-square in K_1(X)!) at x2 = t^{18} (so a1(x2) = t^{70},
    # cancelling a5*u2^4 = t^{70} without needing a3, OR cancelling a5*u2^4 + a3*u2^2 at val 64 < 70.875!!):
    # Try: u2 = 1 + t^9 (th=0!), a5 = t^{42} (> 40.5!), a3 = t^{61} (> 60.75!), a1(X) = t^{42}*X^2 + t^{61}*X + t^{72}
    # at x2 = 1 + t^{18} (so x2 = u2^2 mod t^{18}!!):
    # Wait: u2^2 = 1 + t^{18}, u2^4 = 1 + t^{36}!
    # Put x2 = t^2 (so u2 = t + t^9 has u2^2 = t^2 + t^{18} = x2 + t^{18}!):
    #   a5 = t^{40} (a5*u2 = 41 > 40.5!), a3 = t^{60} (a3*u2 = 61 > 60.75!),
    #   a1(X) = t^{40}*X^2 + t^{60}*X (at x2=t^2: a5*u2^4 + a3*u2^2 + a1(x2) = t^{40}*t^{36} + t^{60}*t^{18} = t^{76} + t^{78} > 70.875!!)!
    #   CHECK: v(a5*u2^5) = 45 < 81, v(a3*u2^3) = 63 < 81, v(a1(x2)*u2) = 45 < 81, AND THEIR SUM = t^{77} + t^{79} < 81!
    #   AND ON THE CURVE F(X, U) = U^8 + t^{40}*U*(U^2 + X)^2 + t^{60}*U*(U^2 + X) + R0(X):
    #   Notice V1 := U^2 + X! Then F(X, U) = (V1^2 + X^2)^2 + a5*U*V1^2 + a3*U*V1 + R0(X)!!
    #   **WHOA!!** Look at that factorization: a5*U*V1^2 + a3*U*V1 HAS ZERO CANCELLATION IN V1 = U^2 + b1(X),
    #   where b1(X) is a root of the char-2 Artin-Schreier quadratic a5*Y^2 + a3*Y + a1(X) = 0!!
    x2_as = fp_mono(2, 1, p, prec)
    u2_as = fp_add(fp_mono(1, 1, p, prec), fp_mono(9, 1, p, prec), p, prec)
    W_as = [[] for _ in range(9)]
    W_as[8] = rx_const(fp_mono(0, 1, p, prec))
    W_as[5] = rx_const(fp_mono(40, 1, p, prec))
    W_as[3] = rx_const(fp_mono(60, 1, p, prec))
    W_as[1] = rx_add(rx_mono(2, 40, 1, p, prec), rx_mono(1, 60, 1, p, prec), p, prec)
    # Set R0(X) = X^4 + t^{72} + const so F(x2, u2) == t^{81} AND X^4 stays unpeeled (Wait: X^4 IS a 4th power -> put X^4 + t^{30}*X^2 + t^{72})
    # Better: V1 = U^2 + X has V1_2 = t^{18}, V2 = V1^2 = t^{36}, V2^2 = t^{72}; u2^8 = t^8 + t^{72} = X^4 + t^{72}!
    # So R0_raw(X) = X^4 + t^{72} + t^{77} + ... => B0(X) = sqrt_8(X^4) = 0 (since X^4 is NOT an 8th power in K_1(X)!!)!
    # THAT MEANS NAIVE 8th-ROOT PEEL IN K_1(X) CANNOT PEEL X^4 AT ALL -> Lambda_{B_1} = v(X) = 2!!
    W_as[0] = rx_mono(4, 0, 1, p, prec)  # X^4!
    ev_as = poly_eval_fp(rx_eval_at_X(W_as, x2_as, p, prec), u2_as, p, prec)
    W_as[0] = rx_add(W_as[0], rx_const(fp_add(fp_mono(M, 1, p, prec), ev_as, p, prec)), p, prec)
    ok_as, _, dv_as = check_outcome4_fp(rx_eval_at_X(W_as, x2_as, p, prec), u2_as, 8, p, prec)
    assert ok_as, f"AS curve failed O4: {dv_as}"
    # Check: (i) naive 3-level {t,X}-peel of W_as[0], (ii) x-NH (T3), (iii) Z_1^o = {U^2 + X^o = 0} (deg 8 -> 4?)!
    G0_as = rx_split_tX_p(W_as[0], p, prec)[0][0]   # X^2 + t^{36}
    C0_as = rx_split_tX_p(G0_as, p, prec)[0][0]     # X + t^{18}
    B0_as = rx_split_tX_p(C0_as, p, prec)[0][0]     # t^9 (X is ODD X-deg -> STAYS in S_B1!!)
    SB1_as = rx_split_tX_p(C0_as, p, prec)[1]       # X! (Lambda_{B_1} = 2 < nu_1 = 18!!)
    # Test Z_1^o = {u2^2 + C0_as(X^o) = 0} (Wait: u2_as = t + t^9 => ut_as = t => ut_as^2 + X = t^2 + X = 0!!):
    ut_as = fp_add(u2_as, rx_eval(B0_as, x2_as, p, prec), p, prec)  # = t!
    W_as_sh = rx_poly_shift_W(W_as, B0_as, p, prec)
    H_Z1_as = rx_add(rx_const(fp_pow(ut_as, 2, p, prec)), SB1_as, p, prec)  # t^2 + X!
    z1_ok, x_c_as, dx_as, _, _, z1_m = hensel_lift_curve_X(H_Z1_as, x2_as, p, prec)
    # Perturb x2_as2 = t^2 + t^{17} (ODD exponent 17 -> CANNOT enter B0_as2 -> FINITE nonzero dx!)
    x2_as2 = fp_add(fp_mono(2, 1, p, prec), fp_mono(17, 1, p, prec), p, prec)
    W_as2 = [[] for _ in range(9)]
    W_as2[8] = rx_const(fp_mono(0, 1, p, prec))
    W_as2[5] = rx_const(fp_mono(40, 1, p, prec))
    W_as2[3] = rx_const(fp_mono(60, 1, p, prec))
    W_as2[1] = rx_add(rx_mono(2, 40, 1, p, prec), rx_mono(1, 60, 1, p, prec), p, prec)
    W_as2[0] = rx_mono(4, 0, 1, p, prec)
    ev_as2 = poly_eval_fp(rx_eval_at_X(W_as2, x2_as2, p, prec), u2_as, p, prec)
    W_as2[0] = rx_add(W_as2[0], rx_const(fp_add(fp_mono(M, 1, p, prec), ev_as2, p, prec)), p, prec)
    ok_as2, _, dv_as2 = check_outcome4_fp(rx_eval_at_X(W_as2, x2_as2, p, prec), u2_as, 8, p, prec)
    assert ok_as2, f"AS2 failed O4: {dv_as2}"
    G0_as2 = rx_split_tX_p(W_as2[0], p, prec)[0][0]
    C0_as2 = rx_split_tX_p(G0_as2, p, prec)[0][0]
    B0_as2 = rx_split_tX_p(C0_as2, p, prec)[0][0]
    ut_as2 = fp_add(u2_as, rx_eval(B0_as2, x2_as2, p, prec), p, prec)
    W_as2_sh = rx_poly_shift_W(W_as2, B0_as2, p, prec)
    H_Z1_as2 = rx_add(rx_const(fp_pow(ut_as2, 2, p, prec)), rx_sub(C0_as2, rx_pow(B0_as2, 2, p, prec), p, prec), p, prec)
    z1_ok2, x_c_as2, dx_as2, _, _, _ = hensel_lift_curve_X(H_Z1_as2, x2_as2, p, prec)
    Bp_as2 = rx_hasse_X(H_Z1_as2, 1, x_c_as2, p, prec)
    _, dz_as2, _ = analyze_curve_newton_drop(W_as2_sh, x_c_as2, ut_as2, Bp_as2, M, p, prec, max_deg=8)
    vdx_as2 = fp_val(dx_as2)
    tvals_as2 = [dz_as2[k] + k * vdx_as2 if dz_as2[k] < INF else INF for k in range(9)]
    F_as2_ut = []
    utp = fp_mono(0, 1, p, prec)
    for cX in W_as2_sh:
        if cX:
            F_as2_ut = rx_add(F_as2_ut, rx_mul(cX, rx_const(utp), p, prec), p, prec)
        utp = fp_mul(utp, ut_as2, p, prec)
    t3_as2, _, _, _, _, m_as2 = hensel_lift_curve_X(F_as2_ut, x2_as2, p, prec)
    out["E1_AS_octic"] = {
        "pt_p1_min": min(na_e1_p1.values()), "pt_p2_min": min(na_e1_p2.values()),
        "curve_x2_val": fp_val(x2_as2), "curve_vdx": vdx_as2,
        "curve_T3": (t3_as2, m_as2),
        "curve_Z1_tvals": tvals_as2[:7],
    }

    # --- (E2) Exact a6-dominant (a7=0) unified 3-level identity + polytope check ---
    # Identity: U^8 + a6 U^6 + a5 U^5 + a4 U^4 + a3 U^3 + a2 U^2 + a1 U + a0
    #   Put V1 = U^2 + b1 (b1 = a4/a6), so even part = V1^4 + a6 V1^3 + a2_t V1 + c0_e,
    #   then b2 = a2_t/a6, V2 = V1^2 + b2, giving:
    #   F(U) = V2^2 + (a6*V1 + a5*U)*V2 + a3_t*U*V1 + a1_hat*U + R0!!
    # Verify exact identity on a full-6-term random F_2[[t]] octic with a7 = 0!
    rng = random.Random(52026)
    a6_id_ok = 0
    for _ in range(20):
        a6_t = fp_mono(21, 1, p, prec)
        b1_t = fp_add(fp_mono(2, 1, p, prec), fp_mono(rng.randint(3, 8), 1, p, prec), p, prec)
        b2_t = fp_add(fp_mono(5, 1, p, prec), fp_mono(rng.randint(6, 12), 1, p, prec), p, prec)
        a5_t = fp_mono(rng.randint(31, 38), 1, p, prec)
        a3_t = fp_mono(rng.randint(51, 58), 1, p, prec)
        a1h_t = fp_mono(rng.randint(71, 78), 1, p, prec)
        r0_t = fp_mono(rng.randint(40, 70), 1, p, prec)
        u_test = fp_add(fp_mono(1, 1, p, prec), fp_mono(4, 1, p, prec), p, prec)
        v1_t = fp_add(fp_pow(u_test, 2, p, prec), b1_t, p, prec)
        v2_t = fp_add(fp_pow(v1_t, 2, p, prec), b2_t, p, prec)
        # RHS: V2^2 + (a6*V1 + a5*U)*V2 + a3_t*U*V1 + a1h*U + R0
        rhs_t = fp_add(
            fp_pow(v2_t, 2, p, prec),
            fp_add(
                fp_mul(fp_add(fp_mul(a6_t, v1_t, p, prec), fp_mul(a5_t, u_test, p, prec), p, prec), v2_t, p, prec),
                fp_add(
                    fp_mul(a3_t, fp_mul(u_test, v1_t, p, prec), p, prec),
                    fp_add(fp_mul(a1h_t, u_test, p, prec), r0_t, p, prec), p, prec
                ), p, prec
            ), p, prec
        )
        # Expand polynomial coeffs in U directly:
        # V2 = U^4 + b1^2 + b2 = U^4 + B2r
        B2r = fp_add(fp_pow(b1_t, 2, p, prec), b2_t, p, prec)
        W_t = [
            fp_add(fp_pow(B2r, 2, p, prec), fp_add(fp_mul(a6_t, fp_mul(b1_t, B2r, p, prec), p, prec), r0_t, p, prec), p, prec),
            fp_add(fp_mul(a5_t, B2r, p, prec), fp_add(fp_mul(a3_t, b1_t, p, prec), a1h_t, p, prec), p, prec),
            fp_mul(a6_t, B2r, p, prec),
            a3_t,
            fp_mul(a6_t, b1_t, p, prec),
            a5_t,
            a6_t,
            [],
            fp_mono(0, 1, p, prec),
        ]
        lhs_t = poly_eval_fp(W_t, u_test, p, prec)
        assert fp_val(fp_add(lhs_t, rhs_t, p, prec)) >= prec
        # And check recovery: b1 = W_t[4]/W_t[6], B2r = W_t[2]/W_t[6], b2 = B2r + b1^2!
        assert fp_val(fp_add(fp_div_exact(W_t[4], W_t[6], p, prec), b1_t, p, prec)) >= prec
        assert fp_val(fp_add(fp_div_exact(W_t[2], W_t[6], p, prec), B2r, p, prec)) >= prec
        a6_id_ok += 1
    out["E2_a6_unified_identity_checks"] = a6_id_ok

    # --- (E3) True curve ALL-4-COUPLING with FINITE nu2 < 4*tau + Level-2 Exit B2 ---
    # M = 81 (4*tau = 40.5): a7 = t^{26}, u2 = t^2, V1_2 = t^{15}, V2_2 = t^{33},
    # s4 = t^{43} (s4*V2 = 76), s2 = t^{62} (s2*V1 = 77), a1h = t^{73} (a1h*u2 = 75 -> ODD, stays in t*G1^2 so 2*nu2 = 75?!
    # Wait: make a1h = t^{74} (a1h*u2 = 76), s4 = t^{42} (s4*V2 = 75 ODD!), s2 = t^{62} (s2*V1 = 77 ODD!),
    # so R0 = t^{66} + t^{75} + t^{76} + t^{77} + t^{81} -> G0 = t^{33} + t^{38} -> dV2 has val 38 (2*nu2 = 76 < 81)!!
    # AND put t^{31}*X in b2_raw (at x2=t^4: val 35 = Lambda_{B_2} < nu_2 = 38!!)!
    x2_e3 = fp_mono(4, 1, p, prec)
    u2_e3 = fp_mono(2, 1, p, prec)
    a7_e3 = rx_const(fp_mono(26, 1, p, prec))
    b1_e3 = rx_const(fp_add(fp_mono(4, 1, p, prec), fp_mono(15, 1, p, prec), p, prec))
    b2_raw_e3 = rx_add(rx_const(fp_add(fp_mono(8, 1, p, prec), fp_mono(33, 1, p, prec), p, prec)),
                       rx_mono(1, 31, 1, p, prec), p, prec)
    s4_e3 = rx_const(fp_mono(42, 1, p, prec))   # s4*V2 = 75 (ODD!)
    s2_e3 = rx_const(fp_mono(62, 1, p, prec))   # s2*V1 = 77 (ODD!)
    a1h_e3 = rx_const(fp_mono(74, 1, p, prec))  # a1h*u2 = 76 (EVEN!)
    W_e3 = [[] for _ in range(9)]
    W_e3[8] = rx_const(fp_mono(0, 1, p, prec))
    W_e3[7] = a7_e3
    W_e3[5] = rx_mul(a7_e3, b1_e3, p, prec)
    W_e3[4] = s4_e3
    W_e3[3] = rx_mul(a7_e3, b2_raw_e3, p, prec)
    W_e3[2] = s2_e3
    W_e3[1] = rx_add(rx_mul(a7_e3, rx_mul(b1_e3, b2_raw_e3, p, prec), p, prec), a1h_e3, p, prec)
    W_e3[0] = rx_add(rx_pow(b2_raw_e3, 2, p, prec),
                     rx_add(rx_mul(s4_e3, b2_raw_e3, p, prec), rx_mul(s2_e3, b1_e3, p, prec), p, prec), p, prec)
    ev_e3 = poly_eval_fp(rx_eval_at_X(W_e3, x2_e3, p, prec), u2_e3, p, prec)
    R0_e3 = rx_const(fp_add(fp_mono(M, 1, p, prec), ev_e3, p, prec))
    W_e3[0] = rx_add(W_e3[0], R0_e3, p, prec)
    ok_e3, _, dv_e3 = check_outcome4_fp(rx_eval_at_X(W_e3, x2_e3, p, prec), u2_e3, 8, p, prec)
    assert ok_e3, f"E3 failed O4: {dv_e3}"
    G0_e3 = rx_split_tX_p(R0_e3, p, prec)[0][0]
    V2_e3 = fp_add(fp_pow(u2_e3, 4, p, prec), rx_eval(b2_raw_e3, x2_e3, p, prec), p, prec)
    nu2_e3 = fp_val(fp_add(V2_e3, rx_eval(G0_e3, x2_e3, p, prec), p, prec))
    H_Z2_e3 = rx_add(rx_const(fp_pow(u2_e3, 4, p, prec)), rx_add(b2_raw_e3, G0_e3, p, prec), p, prec)
    z2_ok3, x_c3, dx3, _, _, _ = hensel_lift_curve_X(H_Z2_e3, x2_e3, p, prec)
    Bp3 = rx_hasse_X(H_Z2_e3, 1, x_c3, p, prec)
    _, dz3, _ = analyze_curve_newton_drop(W_e3, x_c3, u2_e3, Bp3, M, p, prec, max_deg=8)
    vdx3 = fp_val(dx3)
    tvals3 = [dz3[k] + k * vdx3 if dz3[k] < INF else INF for k in range(9)]
    out["E3_ALL4_finite_nu2_Z2o"] = {
        "nu2": nu2_e3, "2nu2": 2 * nu2_e3, "vdx": vdx3,
        "deg2_clean": (tvals3[2] == 2 * nu2_e3 and tvals3[1] > 2 * nu2_e3 and all(tvals3[k] > 2 * nu2_e3 for k in range(3, 9))),
        "tvals": tvals3[:6],
    }

    # --- (E4) Strict M=169 single-pass breaker for a1_hat*U dominance ('B0_ut6' < M!) + 2-pass repair ---
    # Polytope worst case scaled to M = 169 (tau = 21.125):
    #   th = 0 (u2 = 1 + t^{10}), v1 = 32 (V1_2 = t^{32}), v2 = 74 (V2_2 = t^{74}, 2*v2 = 148),
    #   a7 = t^{54}: check O4:
    #     a7=54>21.1, a7+th=54>42.2, a7+v1=86>63.3, a7+th+v1=86>84.5,
    #     a7+v2=128>105.6, a7+th+v2=128>126.75, a7+v1+v2=160>147.875!
    #   a1_hat = t^{152} (= 8*19! > 7*tau=147.875, strictly dominates a7*u2*V1*V2 = 160!!)!
    #   Pass 1: G0 gets t^{76} -> C0 gets t^{38} -> B0 gets t^{19} -> v(ut1) = 19!
    #   CHECK B0_ut6: a7 + th + 6*19 = 54 + 0 + 114 = 168 < 169!! **STRICT BREAK!!**
    #   Pass 2 (absorb a1_hat*B0 into R0!): remaining coupling is min(a1_hat + 19 = 171, a7*u2*V1*V2 = 160) = 160 -> v(ut2) = 20!
    #   CHECK B0_ut6 after Pass 2: 54 + 0 + 6*20 = 174 >= 169!! **REPAIRED!!**
    M4 = 169
    prec4 = 240
    u2_e4 = fp_add(fp_mono(0, 1, p, prec4), fp_mono(10, 1, p, prec4), p, prec4)
    b1_e4 = fp_add(fp_pow(u2_e4, 2, p, prec4), fp_mono(32, 1, p, prec4), p, prec4)
    b2_raw_e4 = fp_add(fp_pow(u2_e4, 4, p, prec4), fp_mono(74, 1, p, prec4), p, prec4)
    a7_e4 = fp_mono(54, 1, p, prec4)
    a1h_e4 = fp_mono(152, 1, p, prec4)
    W_e4 = [
        fp_pow(b2_raw_e4, 2, p, prec4),
        fp_add(fp_mul(a7_e4, fp_mul(b1_e4, b2_raw_e4, p, prec4), p, prec4), a1h_e4, p, prec4),
        [],
        fp_mul(a7_e4, b2_raw_e4, p, prec4),
        [],
        fp_mul(a7_e4, b1_e4, p, prec4),
        [],
        a7_e4,
        fp_mono(0, 1, p, prec4),
    ]
    ev_e4 = poly_eval_fp(W_e4, u2_e4, p, prec4)
    R0_e4 = fp_add(fp_mono(M4, 1, p, prec4), ev_e4, p, prec4)
    W_e4[0] = fp_add(W_e4[0], R0_e4, p, prec4)
    ok_e4, _, _ = check_outcome4_fp(W_e4, u2_e4, 8, p, prec4)
    assert ok_e4
    b2_e4 = fp_add(b2_raw_e4, fp_pow(b1_e4, 2, p, prec4), p, prec4)
    G0_e4_1 = fp_split_p(R0_e4, p)[0]
    C0_e4_1 = fp_split_p(fp_add(b2_e4, G0_e4_1, p, prec4), p)[0]
    B0_e4_1 = fp_split_p(fp_add(b1_e4, C0_e4_1, p, prec4), p)[0]
    W_e4_p1 = poly_shift_fp(W_e4, B0_e4_1, p, prec4)
    ut_e4_p1 = fp_add(u2_e4, B0_e4_1, p, prec4)
    na_e4_p1 = {j: fp_val(W_e4_p1[j]) + j * fp_val(ut_e4_p1) for j in (7, 6, 5, 3)}
    # Pass 2: absorb a1_hat * B0_e4_1 into R0!
    R0_e4_2 = fp_add(fp_add(R0_e4, fp_pow(G0_e4_1, 2, p, prec4), p, prec4), fp_mul(a1h_e4, B0_e4_1, p, prec4), p, prec4)
    G0_e4_2 = fp_add(G0_e4_1, fp_split_p(R0_e4_2, p)[0], p, prec4)
    C0_e4_2 = fp_split_p(fp_add(b2_e4, G0_e4_2, p, prec4), p)[0]
    B0_e4_2 = fp_split_p(fp_add(b1_e4, C0_e4_2, p, prec4), p)[0]
    W_e4_p2 = poly_shift_fp(W_e4, B0_e4_2, p, prec4)
    ut_e4_p2 = fp_add(u2_e4, B0_e4_2, p, prec4)
    na_e4_p2 = {j: fp_val(W_e4_p2[j]) + j * fp_val(ut_e4_p2) for j in (7, 6, 5, 3)}
    out["E4_a1h_breaker"] = {
        "M": M4,
        "p1_ut": fp_val(ut_e4_p1), "p1_nonadd": na_e4_p1, "p1_breaks": min(na_e4_p1.values()) < M4,
        "p2_ut": fp_val(ut_e4_p2), "p2_nonadd": na_e4_p2, "p2_repairs": min(na_e4_p2.values()) >= M4,
    }

    # --- (E5) Exact Fraction probe of O1-d8 (deep additive W^8 + a4 W^4 + a2 W^2 + a1 W - P(V)) ---
    # Check whether 3-level Case-4 zoom (with a4 > M/2, a2 > 3M/4, a1 > 7M/8) contracts M - mu_j
    # below p^{j-1}*delta_tot (needed to enter F_lin^{(3)}) in O(1) zooms!
    # Model: at p=2, e=3, after K zooms of total radius D = sum delta_i (normalize D = 1),
    # let m1, m2, m3 be the raw derivative Gauss gaps (M - mu_j) BEFORE the last zoom delta = 1:
    # Actually test directly on the exact 3-level Case 4 failure region at M = 64, delta = 1:
    #   New raw vals: mu1' = mu1 + 1, mu2' = mu2 + 2, mu3' = mu3 + 4; mu4' >= min(mu1, mu2, mu3).
    #   Effective vals:
    #     m1e = min(M, mu1', 7*M/8 + mu4'/8)
    #     m2e = min(M, mu2', 3*M/4 + mu4'/4)
    #     m3e = min(M, mu3', M/2 + mu4'/2)
    #   Case 2 (V-NH) fails if 2*m1e >= M + m2e OR 3*M - 4*m1e + m3e <= 0 OR 7*M - 8*m1e + mu4' <= 0;
    #   Case 3 (deg-2/4 drop via G_{r*}^add at layer 2 or layer 3) fails if:
    #     layer-2 (deg-2): m2e >= m1e OR 2*m2e >= m1e + m3e OR m1e - 2*m2e + m3e <= 0 OR 3*m1e - 4*m2e + mu4' <= 0;
    #     layer-3 (deg-4): m3e >= min(m1e, m2e) OR m2e - 2*m3e + mu4' <= 0.
    #   Measure max (M - m3e)/1 and max (M - m2e)/1 and max (M - m1e)/1 over ALL Case-4 states!
    M_o1 = Fraction(64)
    max_g1 = Fraction(0)
    max_g2 = Fraction(0)
    max_g3 = Fraction(0)
    o1_cnt = 0
    for mu1 in range(0, 64, 2):
        for mu2 in range(0, 64, 2):
            for mu3 in range(0, 64, 2):
                mu4_n = Fraction(min(mu1, mu2, mu3))
                mu1_n = Fraction(mu1 + 1)
                mu2_n = Fraction(mu2 + 2)
                mu3_n = Fraction(mu3 + 4)
                m1e = min(M_o1, mu1_n, Fraction(7, 8) * M_o1 + mu4_n / 8)
                m2e = min(M_o1, mu2_n, Fraction(3, 4) * M_o1 + mu4_n / 4)
                m3e = min(M_o1, mu3_n, Fraction(1, 2) * M_o1 + mu4_n / 2)
                if min(m1e, m2e, m3e) >= M_o1:
                    continue
                # Case 2 (V-NH) fires?
                c2_fires = (
                    m1e < M_o1
                    and 2 * m1e < M_o1 + m2e
                    and 4 * m1e < 3 * M_o1 + m3e
                    and 8 * m1e < 7 * M_o1 + mu4_n
                )
                # Case 3a (layer-2 deg-2 drop) fires?
                c3a_fires = (
                    m2e < min(m1e, M_o1)
                    and 2 * m2e < m1e + m3e
                    and 4 * m2e < 3 * m1e + mu4_n
                )
                # Case 3b (layer-3 deg-4 drop) fires?
                c3b_fires = (
                    m3e < min(m1e, m2e, M_o1)
                    and 2 * m3e < min(m1e, m2e) + mu4_n
                )
                if not (c2_fires or c3a_fires or c3b_fires):
                    o1_cnt += 1
                    g1 = M_o1 - m1e
                    g2 = M_o1 - m2e
                    g3 = M_o1 - m3e
                    if g1 > max_g1:
                        max_g1 = g1
                    if g2 > max_g2:
                        max_g2 = g2
                    if g3 > max_g3:
                        max_g3 = g3
    out["E5_O1_d8_case4_zoom"] = {
        "case4_states": o1_cnt,
        "max_gap_m1": max_g1,
        "max_gap_m2": max_g2,
        "max_gap_m3": max_g3,
    }

    return out


# ==============================================================================
# MAIN RUNNER
# ==============================================================================

def main():
    print("=" * 80)
    print("PART 1 (FRONT 5a): p = 3, d = 9 MULTI-MONOMIAL O2 — EXACT POLYTOPE PROBES")
    print("=" * 80)
    p3_poly = probe_p3_d9_multimonomial_polytope()
    print(f"Polytope tau={p3_poly['tau']}, M=9*tau={p3_poly['m9']}:")
    print(f"  [1] s6*V^2 dominant vs active s8:       {p3_poly['s6_vs_s8_cnt']} single-pass fails | worst={p3_poly['s6_vs_s8_fails'][:2]}")
    print(f"  [2] q10*V dominant vs active s8/s6/q12: {p3_poly['q10_cnt']} single-pass fails | worst={p3_poly['q10_fails'][:2]}")
    print(f"  [3] q11*U*V dominant vs active s8/q12:  {p3_poly['q11_cnt']} single-pass fails | worst={p3_poly['q11_fails'][:2]}")
    print(f"  [4] q12*U^2*V dominant vs active s8:    {p3_poly['q12_cnt']} single-pass fails | worst={p3_poly['q12_fails'][:2]}")
    print(f"  [5] q02*(U-c)^2 (non-sq Delta_2) fails: {p3_poly['q02_cnt']} single-pass fails | worst={p3_poly['q02_fails'][:2]}")

    print("\nExit B2 curve multiplier max (9*tau - 3*nu)/(nu - lamB) by coupling monomial:")
    b2_mult = probe_p3_d9_exit_b2_multi_multiplier()
    for name, (mr, w) in b2_mult.items():
        print(f"  [{name:10s}] max ratio = {str(mr):8s} (ceil={int(mr) + (1 if mr.denominator > 1 else 0)}) | worst={w}")

    print("\n" + "=" * 80)
    print("PART 2 (FRONT 5a): p = 3, d = 9 TRUE 2-VARIABLE CURVE F_3[[t]][X][W] LAB")
    print("=" * 80)
    p3_curve = run_p3_d9_curve_lab()
    for r in p3_curve:
        print(f"  {r['label']}:")
        print(f"    vV={r['vV']}, nu={r['nu']}, lam_B={r['lam_B']}, v_ut2={r['v_ut2']}, "
              f"min_nonadd={r['min_nonadd']}/91, add3={r['add3']}(>60.6), add1={r['add1']}(>80.8), O1={r['o1_collapse']}")
        print(f"    x-NH(T3)={r['t3_ok']}(m={r['t3_margin']}) | Z^o={r['zo_status']}")

    print("\n" + "=" * 80)
    print("PART 3 (FRONT 5b): p = 2, d = 8 NON-PURE OCTICS — EXACT POLYTOPE PROBES")
    print("=" * 80)
    p2_poly = probe_p2_d8_full_coupling_polytope()
    print(f"Polytope tau={p2_poly['tau']}, M=8*tau={p2_poly['m8']}:")
    print(f"  [Level-1 Exit B2 Z_1^o (deg 8->4)] {p2_poly['lvl1_cnt']} cases, "
          f"max (8*tau - 2*nu2)/(nu1 - lamB1) = {p2_poly['lvl1_max_r']} | worst={p2_poly['lvl1_worst']}")
    print(f"  [Adversarial s2*V1 dominance] Pass-1 fails: {p2_poly['s2_p1_cnt']} (worst={p2_poly['s2_p1_worst'][:1]})")
    print(f"                                Pass-2 fails: {p2_poly['s2_p2_cnt']} (worst={p2_poly['s2_p2_worst'][:1]})")
    print(f"  [Adversarial a1h*U dominance] Pass-1 fails: {p2_poly['a1_p1_cnt']} (worst={p2_poly['a1_p1_worst'][:1]})")
    print(f"                                Pass-2 fails: {p2_poly['a1_p2_cnt']} (worst={p2_poly['a1_p2_worst'][:1]})")

    print("\n" + "=" * 80)
    print("PART 4 (FRONT 5b): p = 2, d = 8 TRUE 2-VARIABLE CURVE F_2[[t]][X][W] LAB")
    print("=" * 80)
    p2_curve, brk_s2, degen_p2 = run_p2_d8_curve_lab()
    for r in p2_curve:
        print(f"  {r['label']}:")
        print(f"    vV1={r['vV1']}, vV2={r['vV2']}, nu2={r['nu2']}, nu1={r['nu1']}, "
              f"lam_B2={r['lam_B2']}, lam_B1={r['lam_B1']}, v_ut2={r['v_ut2']}, "
              f"min_nonadd={r['min_nonadd']}/81, O1-d8={r['o1_d8']}")
        print(f"    x-NH(T3)={r['t3_ok']}(m={r['t3_marg']}) | Z2^o={r['z2_status']} | Z1^o={r['z1_status']}")
    print("\n  STRICT SINGLE-PASS BREAKER (M=169, s2*V1 dominance) + 2-PASS PEEL REPAIR:")
    print(f"    M={brk_s2['M']}, tau={brk_s2['tau']}:")
    print(f"    Pass 1: v_ut={brk_s2['v_ut_p1']}, nonadd={brk_s2['nonadd_p1']} -> BREAKS_M={brk_s2['p1_breaks_M']}")
    print(f"    Pass 2: v_ut={brk_s2['v_ut_p2']}, nonadd={brk_s2['nonadd_p2']} -> REPAIRS_M={brk_s2['p2_repairs_M']}")
    print("\n  DEGENERATE OCTIC BLOCKS (a_7 = 0 strata):")
    for tag, msg in degen_p2:
        print(f"    {tag:24s}: {msg}")

    print("\n" + "=" * 80)
    print("PART 5: DEEP ADVERSARIAL STRIKES (FRONT 5a + FRONT 5b)")
    print("=" * 80)
    ds5a = run_deep_strike_front5a()
    print("  [5a-D1] Explicit s6*V^2 + s8*U^2*V^2 breaker (M=161, s6=t^108, s8=t^126, u2=t^18, V2=1):")
    d1 = ds5a["D1_s6_breaker"]
    print(f"    Pass-1 naive peel:   v_ut={d1['p1_ut']}, s8_ut^2={d1['p1_nonadd2']}/{d1['M']} (BREAKS={d1['p1_min'] < d1['M']})")
    print(f"    Pass-2 naive peel:   v_ut={d1['p2_ut']}, s8_ut^2={d1['p2_nonadd2']}/{d1['M']} (STILL_BREAKS={d1['p2_min'] < d1['M']})")
    print(f"    2-Stage L_V-peel:    v_ut={d1['LV_ut']}, s8_ut^2={d1['LV_nonadd2']}/{d1['M']} (REPAIRED={d1['LV_min'] >= d1['M']})")
    cnt_b2, worst_b2 = ds5a["D2_BranchII_a7_lt_a8_fails"]
    print(f"  [5a-D2] Branch-II non-integral w0=a7/a8 (2*tau < v(a7) < v(a8)) polytope fails: {cnt_b2} | worst={worst_b2}")
    d3 = ds5a["D3_sqDelta2_cover"]
    print(f"  [5a-D3] Non-rational square Delta_2(X)=t^72*X (M=91, v(q02)=68 < 7*tau=70.77):")
    print(f"    Trace center (b=0):  v_ut={d3['trace_v_ut']}, min_nonadd={d3['trace_min_nonadd']}/91, q02*ut^2={d3['trace_nonadd2']}/91 (FAILS O1={d3['trace_min_nonadd'] < 91}), T3={d3['trace_T3']}")
    print(f"    2-fold cover T^2=X:  q02==0? {d3['cover_q02_is_zero']}, vV2={d3['cover_vV2']}, nu={d3['cover_nu']}, lamB={d3['cover_lamB']}")
    d5 = ds5a["D5_Q2_cancel_ExitB2"]
    print(f"  [5a-D5] Internal Q_2 cancellation (v(s6)={d5['v_s6']}<30.33) + finite nu={d5['nu']} + Exit B2 (lamB={d5['lamB']}):")
    print(f"    Z^o deg3_clean={d5['deg3_clean']}, tvals={d5['tvals']}")
    print(f"  [5a-D4] General cubic block note: {ds5a['D4_general_cubic_note']}")

    ds5b = run_deep_strike_front5b()
    e1 = ds5b["E1_AS_octic"]
    print("  [5b-E1] Artin-Schreier-coupled degenerate octic U^8 + a5*U^5 + a3*U^3 + a1*U + a0 (M=81):")
    print(f"    Point (a5*u2^4 cancels a3*u2^2 at 70 < 7*tau): Pass-1 min={e1['pt_p1_min']}/81, Pass-2 min={e1['pt_p2_min']}/81")
    print(f"    Curve (x2=t^2+t^17, a1(X)=t^40*X^2+t^60*X): vdx={e1['curve_vdx']}, T3={e1['curve_T3']}, Z1^o tvals={e1['curve_Z1_tvals']}")
    print(f"  [5b-E2] Exact a6-dominant unified 3-level identity (a7=0, all 6 terms live): {ds5b['E2_a6_unified_identity_checks']}/20 exact checks passed")
    e3 = ds5b["E3_ALL4_finite_nu2_Z2o"]
    print(f"  [5b-E3] ALL-4-coupling curve with FINITE nu2={e3['nu2']} (2nu2={e3['2nu2']}<81) & Level-2 Exit B2:")
    print(f"    Z2^o deg2_clean={e3['deg2_clean']}, vdx={e3['vdx']}, tvals={e3['tvals']}")
    e4 = ds5b["E4_a1h_breaker"]
    print(f"  [5b-E4] Strict M={e4['M']} single-pass breaker (a1_hat*U dominance -> B0_ut6 < M!) + 2-pass repair:")
    print(f"    Pass 1: v_ut={e4['p1_ut']}, nonadd={e4['p1_nonadd']} -> BREAKS_M={e4['p1_breaks']}")
    print(f"    Pass 2: v_ut={e4['p2_ut']}, nonadd={e4['p2_nonadd']} -> REPAIRS_M={e4['p2_repairs']}")
    e5 = ds5b["E5_O1_d8_case4_zoom"]
    print(f"  [5b-E5] O1-d8 (deep additive W^8+a4*W^4+a2*W^2+a1*W-P(V)) Case-4 zoom probe (M=64, delta=1):")
    print(f"    Case-4 states={e5['case4_states']}, max (M - m1e)/delta={e5['max_gap_m1']}, "
          f"max (M - m2e)/delta={e5['max_gap_m2']}, max (M - m3e)/delta={e5['max_gap_m3']}")


if __name__ == "__main__":
    main()
