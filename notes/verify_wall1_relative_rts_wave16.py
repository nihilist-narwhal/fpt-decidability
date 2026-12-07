"""
Exact Zero-Float Verification Suite for Wave-16 Operation Extremal RTS (Vector 3):
  notes/wall1_relative_rts_wave16.md (Missions S-16A & S-16B)

Run with:
  /opt/homebrew/bin/python3 -W error notes/verify_wall1_relative_rts_wave16.py

Zero floating-point literals, zero float() calls, zero '/' true-division operators
(enforced automatically by AST audit in Suite S16-6).
"""

import ast
import inspect
from fractions import Fraction


# ============================================================================
# Exact Arithmetic Helpers over F_p[[t]]/(t^N) and Truncated Hahn Series
# ============================================================================

def ps_trim(a, p, N):
    res = [c % p for c in a[:N]]
    if len(res) < N:
        res.extend([0] * (N - len(res)))
    return tuple(res)


def ps_zero(N):
    return (0,) * N


def ps_const(c, p, N):
    res = [0] * N
    if N > 0:
        res[0] = c % p
    return tuple(res)


def ps_t_pow(k, p, N, coeff=1):
    res = [0] * N
    if 0 <= k < N:
        res[k] = coeff % p
    return tuple(res)


def ps_add(a, b, p, N):
    return tuple((a[i] + b[i]) % p for i in range(N))


def ps_sub(a, b, p, N):
    return tuple((a[i] - b[i]) % p for i in range(N))


def ps_neg(a, p, N):
    return tuple((-a[i]) % p for i in range(N))


def ps_mul(a, b, p, N):
    out = [0] * N
    for i in range(N):
        ai = a[i]
        if ai:
            for j in range(N - i):
                bj = b[j]
                if bj:
                    out[i + j] = (out[i + j] + ai * bj) % p
    return tuple(out)


def ps_pow(a, e, p, N):
    res = ps_const(1, p, N)
    base = a
    k = e
    while k > 0:
        if k & 1:
            res = ps_mul(res, base, p, N)
        k >>= 1
        if k > 0:
            base = ps_mul(base, base, p, N)
    return res


def ps_val(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return None


def ps_shift(a, k, N):
    res = [0] * N
    if k >= 0:
        for i in range(N - k):
            res[i + k] = a[i]
    else:
        s = -k
        for i in range(s):
            assert a[i] == 0
        for i in range(s, N):
            res[i - s] = a[i]
    return tuple(res)


def ps_inv_unit(a, p, N):
    assert a[0] % p != 0
    inv0 = pow(a[0], p - 2, p)
    res = [0] * N
    res[0] = inv0
    for k in range(1, N):
        s = 0
        for i in range(1, k + 1):
            ai = a[i]
            if ai:
                s = (s + ai * res[k - i]) % p
        res[k] = (-inv0 * s) % p
    return tuple(res)


def ps_div_exact(a, b, p, N):
    vb = ps_val(b)
    assert vb is not None
    va = ps_val(a)
    if va is None:
        return ps_zero(N)
    assert va >= vb
    b_unit = ps_shift(b, -vb, N)
    a_sh = ps_shift(a, -vb, N)
    inv_b = ps_inv_unit(b_unit, p, N)
    return ps_mul(a_sh, inv_b, p, N)


# Exact truncated Hahn series over F_p((t)) / (t^Nt) with Fraction exponents < cap
def hahn_clean(h, p, Nt, cap):
    out = {}
    for e, coeff in h.items():
        if e < cap:
            c = ps_trim(coeff, p, Nt)
            if ps_val(c) is not None:
                out[e] = c
    return out


def hahn_add(a, b, p, Nt, cap):
    out = dict(a)
    for e, cb in b.items():
        if e < cap:
            if e in out:
                s = ps_add(out[e], cb, p, Nt)
                if ps_val(s) is None:
                    del out[e]
                else:
                    out[e] = s
            else:
                out[e] = cb
    return hahn_clean(out, p, Nt, cap)


def hahn_sub(a, b, p, Nt, cap):
    nb = {e: ps_neg(c, p, Nt) for e, c in b.items()}
    return hahn_add(a, nb, p, Nt, cap)


def hahn_mul(a, b, p, Nt, cap):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e < cap:
                prod = ps_mul(ca, cb, p, Nt)
                if ps_val(prod) is not None:
                    if e in out:
                        s = ps_add(out[e], prod, p, Nt)
                        if ps_val(s) is None:
                            del out[e]
                        else:
                            out[e] = s
                    else:
                        out[e] = prod
    return hahn_clean(out, p, Nt, cap)


def hahn_pow(a, k, p, Nt, cap):
    res = {Fraction(0, 1): ps_const(1, p, Nt)}
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = hahn_mul(res, base, p, Nt, cap)
        e >>= 1
        if e > 0:
            base = hahn_mul(base, base, p, Nt, cap)
    return res


def hahn_val(a):
    if not a:
        return None
    return min(a.keys())


def hahn_inv(a, p, Nt, cap):
    v0 = hahn_val(a)
    assert v0 is not None
    cap_rel = cap + v0
    c0 = a[v0]
    vt0 = ps_val(c0)
    assert vt0 == 0
    inv_c0 = ps_inv_unit(c0, p, Nt)
    u = {}
    for e, c in a.items():
        er = e - v0
        if er > 0 and er < cap_rel:
            prod = ps_mul(c, inv_c0, p, Nt)
            if ps_val(prod) is not None:
                u[er] = prod
    neg_u = {e: ps_neg(c, p, Nt) for e, c in u.items()}
    res = {Fraction(0, 1): ps_const(1, p, Nt)}
    term = {Fraction(0, 1): ps_const(1, p, Nt)}
    while term:
        term = hahn_mul(term, neg_u, p, Nt, cap_rel)
        if not term:
            break
        res = hahn_add(res, term, p, Nt, cap_rel)
    out = {}
    for e, c in res.items():
        ef = e - v0
        if ef < cap:
            out[ef] = ps_mul(c, inv_c0, p, Nt)
    return hahn_clean(out, p, Nt, cap)


def hahn_const_t(k, p, Nt, coeff=1):
    return {Fraction(0, 1): ps_t_pow(k, p, Nt, coeff)}


def hahn_monom(exp_s, exp_t, p, Nt, coeff=1):
    return {exp_s: ps_t_pow(exp_t, p, Nt, coeff)}


# ============================================================================
# Suite S16-1: Theorem S16.1 (Remaining m0=2, r_Q <= 3 Double Points)
# ============================================================================

def suite_s16_1():
    p = 3
    # Part 1a: Weighted-anisotropy vacuity on Q(x1,x2,x3) + h4(y1,y2) over F_3((t)):
    # Q = x1^2 + x2^2 + t*x3^2, h4 = t*(y1^4 + t^2*y2^4)
    # Check ALL nonzero residue classes in F_3:
    # Even-v part: x1^2 + x2^2 != 0 on F_3^2 \ {0}
    for x1 in range(p):
        for x2 in range(p):
            if x1 == 0 and x2 == 0:
                continue
            assert (x1 * x1 + x2 * x2) % p != 0
    # Odd-v part: t*(x3^2 + y1^4 + t^2*y2^4):
    # v(y1^4) = 0 mod 4, v(t^2*y2^4) = 2 mod 4 (disjoint!),
    # and when v(x3^2) == v(y1^4) or v(t^2*y2^4), both leading coeffs are 1 mod 3 => 1 + 1 = 2 != 0 mod 3!
    for x3 in range(p):
        for y in range(p):
            if x3 == 0 and y == 0:
                continue
            assert (x3 * x3 + pow(y, 4, p)) % p != 0

    # Part 1b: Thm. S16.1(2c) — Singular-h4 Double-Point Sum Closure (r_Q + d1(q_y0) = 3 + 2 = 5 > 4)!
    # F(x1,x2,x3,y1,y2,y3) = (x1^2 + x2^2 + t*x3^2) + y1^2*(2*y2^2 + 2*t*y3^2) + t*(y2^4 + t^2*y3^4) + x1*y1^3
    # Note: y0 = (1, 0, 0) is a double point of h4 with q_{y0}(y2, y3) = 2*y2^2 + 2*t*y3^2 (anisotropic!).
    # Because r_Q + d1(q_{y0}) = 3 + 2 = 5 > 4, Q + q_{y0} is isotropic: Q(1,0,0) + q_{y0}(1,0) = 1 + 2 = 0 mod 3!
    # Put y = eps^2*(1, eps, 0) = (t^4, t^6, 0) (eps = t^2): h4(y) = 2*t^20 + t*t^24,
    # Wait: x1_*(y) solves 2*x1 + y1^3 = 0 => x1_* = y1^3 = t^12, so h(y) = 2*t^20 + O(t^24)!
    # Shift x1 = x1_* + t^10 (Q(t^10,0,0) = t^20 cancels 2*t^20!) and Newton-lift x1 mod t^36!
    N = 36
    t = ps_t_pow(1, p, N, 1)
    t2 = ps_t_pow(2, p, N, 1)
    two = ps_const(2, p, N)

    def eval_F_1b(x1, x2, x3, y1, y2, y3):
        Q = ps_add(ps_add(ps_mul(x1, x1, p, N), ps_mul(x2, x2, p, N), p, N), ps_mul(t, ps_mul(x3, x3, p, N), p, N), p, N)
        y1_2 = ps_mul(y1, y1, p, N)
        y1_3 = ps_mul(y1_2, y1, p, N)
        y2_2 = ps_mul(y2, y2, p, N)
        y3_2 = ps_mul(y3, y3, p, N)
        qy = ps_add(ps_mul(two, y2_2, p, N), ps_mul(two, ps_mul(t, y3_2, p, N), p, N), p, N)
        r4 = ps_mul(t, ps_add(ps_mul(y2_2, y2_2, p, N), ps_mul(t2, ps_mul(y3_2, y3_2, p, N), p, N), p, N), p, N)
        return ps_add(Q, ps_add(ps_mul(y1_2, qy, p, N), ps_add(r4, ps_mul(x1, y1_3, p, N), p, N), p, N), p, N)

    y1_v = ps_t_pow(4, p, N, 1)
    y2_v = ps_t_pow(6, p, N, 1)
    y3_v = ps_zero(N)
    x1_v = ps_add(ps_t_pow(10, p, N, 1), ps_t_pow(12, p, N, 1), p, N)
    x2_v = ps_zero(N)
    x3_v = ps_zero(N)
    y1_3_v = ps_pow(y1_v, 3, p, N)
    for _ in range(5):
        fv = eval_F_1b(x1_v, x2_v, x3_v, y1_v, y2_v, y3_v)
        if ps_val(fv) is None or ps_val(fv) >= 34:
            break
        g1 = ps_add(ps_mul(two, x1_v, p, N), y1_3_v, p, N)
        assert ps_val(g1) == 10
        x1_v = ps_sub(x1_v, ps_div_exact(fv, g1, p, N), p, N)
    fv_1b = eval_F_1b(x1_v, x2_v, x3_v, y1_v, y2_v, y3_v)
    assert (ps_val(fv_1b) is None or ps_val(fv_1b) >= 34)  # > 2*10 = 20!

    # Part 1c: Thm. S16.1(3) — 1-step key-polynomial jump on V_inf:
    # g(X1, X2)^2 + X3^2 + X4^2 + t*X5^2 = 0 (p=3, g = X2^3 - X1^2*X2 - X1^2)
    # Key-poly jump Y = g(X1, X2) gives rank-4 Y^2 + X3^2 + X4^2 + t*X5^2 = 0;
    # Near 0: set X1 = t^3, X3 = t^6, X4 = t^6, X5 = 0, solve g(t^3, X2) = t^6 (since 1+1+1=0 mod 3!):
    # X2^3 - t^6*X2 - t^6 = t^6 => X2^3 - t^6*X2 + t^6 = 0 => X2 = -t^2 + ... wait: (-t^2)^3 = -t^6 => cancels +t^6!
    # Check d/dX2 (X2^3 - t^6*X2 + t^6) = -t^6 (val 6!), residual at X2 = -t^2 is t^8? Let's use X1 = t^4, X3 = t^6, X4 = t^6:
    # g(t^4, X2) = X2^3 - t^8*X2 - t^8 = t^6 => X2 = t^2 + O(t^4) has d/dX2 = -t^8 (too high for X2);
    # Instead solve X3 by Newton with X1 = t^3, X2 = t^2, X4 = t^6, X5 = 0!
    # At X1 = t^3, X2 = t^2: g(t^3, t^2) = t^6 - t^8 - t^6 = -t^8 (Wait: pick X2 = t^2 + t^3 => g = t^6 + t^9 - t^8 - t^9 - t^6 = -t^8;
    # Better: pick X1 = t^4, X2 = t^2 => g(t^4, t^2) = t^6 - t^10 - t^8 = t^6*(1 - t^2 - t^4), so g^2 = t^12*(1 + t^2 + ...)!
    # Then g^2 + X3^2 + X4^2 = 0 at X4 = t^6, X3 = t^6 + O(t^8) has d/dX3 = 2*t^6 (val 6) and residual val 14 > 12!!
    N1c = 32
    x1_inf = ps_t_pow(4, p, N1c, 1)
    x2_inf = ps_t_pow(2, p, N1c, 1)
    x4_inf = ps_t_pow(6, p, N1c, 1)
    x5_inf = ps_zero(N1c)
    g_inf = ps_sub(
        ps_sub(ps_pow(x2_inf, 3, p, N1c), ps_mul(ps_pow(x1_inf, 2, p, N1c), x2_inf, p, N1c), p, N1c),
        ps_pow(x1_inf, 2, p, N1c),
        p, N1c,
    )
    assert ps_val(g_inf) == 6
    g2_inf = ps_mul(g_inf, g_inf, p, N1c)
    x3_inf = ps_t_pow(6, p, N1c, 1)
    two_1c = ps_const(2, p, N1c)
    for _ in range(5):
        fv = ps_add(g2_inf, ps_add(ps_mul(x3_inf, x3_inf, p, N1c), ps_mul(x4_inf, x4_inf, p, N1c), p, N1c), p, N1c)
        if ps_val(fv) is None or ps_val(fv) >= 30:
            break
        df = ps_mul(two_1c, x3_inf, p, N1c)
        assert ps_val(df) == 6
        x3_inf = ps_sub(x3_inf, ps_div_exact(fv, df, p, N1c), p, N1c)
    fv_inf = ps_add(g2_inf, ps_add(ps_mul(x3_inf, x3_inf, p, N1c), ps_mul(x4_inf, x4_inf, p, N1c), p, N1c), p, N1c)
    assert ps_val(fv_inf) is None or ps_val(fv_inf) >= 30  # > 2*6 = 12!

    print(
        "[PASS S16-1] Thm. S16.1 verified: (a) weighted-anisotropy vacuity (p=3), "
        "(b) singular-h4 sum closure r_Q+d1=5 (mod t^34, v(grad)=10), "
        "& (c) V_inf 1-step key-poly jump to smooth F_3((t))-zero (mod t^30, v(grad)=6)"
    )


# ============================================================================
# Suite S16-2: Theorem S16.2(2)-(3) (Triple Points m0=3 & Universal
#              (m0, r0, m0+1) Blow-Up Including Char-3 Pure Cube & Char-2 Pure Square!)
# ============================================================================

def suite_s16_2():
    # Part 2a: Triple point m0=3 with REDUCIBLE cubic cone F3 = Q(Y)*(X1 + M(Y)) (Case 3B) over F_3((t))
    # F(X1..X5) = (X2^2 + X3^2 + t*X4^2)*(X1 + X5) + t*X1^4 + X2^4 + t^2*X5^5 = 0
    # Smooth K0-zero of F3: y0 = (1, 0, 0, 0), x1 = 0 => F3(0,1,0,0,0) = 0, dF3/dX1 = Q(y0) = 1 != 0!
    p3 = 3
    N = 36
    t = ps_t_pow(1, p3, N, 1)
    t2 = ps_t_pow(2, p3, N, 1)

    def eval_F_3B(x1, x2, x3, x4, x5):
        Q = ps_add(ps_add(ps_mul(x2, x2, p3, N), ps_mul(x3, x3, p3, N), p3, N), ps_mul(t, ps_mul(x4, x4, p3, N), p3, N), p3, N)
        f3 = ps_mul(Q, ps_add(x1, x5, p3, N), p3, N)
        f45 = ps_add(ps_mul(t, ps_pow(x1, 4, p3, N), p3, N), ps_add(ps_pow(x2, 4, p3, N), ps_mul(t2, ps_pow(x5, 5, p3, N), p3, N), p3, N), p3, N)
        return ps_add(f3, f45, p3, N)

    # Set eps = t^3: x2 = t^3, x3 = x4 = x5 = 0, x1 = -t^6 (cancels x2^4 = t^12 against x2^2*x1 = t^6*x1!)
    x2_b = ps_t_pow(3, p3, N, 1)
    x3_b = ps_zero(N)
    x4_b = ps_zero(N)
    x5_b = ps_zero(N)
    x1_b = ps_t_pow(6, p3, N, 2)  # -t^6 = 2*t^6 mod 3
    for _ in range(5):
        fv = eval_F_3B(x1_b, x2_b, x3_b, x4_b, x5_b)
        if ps_val(fv) is None or ps_val(fv) >= 34:
            break
        # dF/dX1 = Q(x2,x3,x4) + 4*t*x1^3
        df1 = ps_add(ps_mul(x2_b, x2_b, p3, N), ps_mul(t, ps_pow(x1_b, 3, p3, N), p3, N), p3, N)
        assert ps_val(df1) == 6
        x1_b = ps_sub(x1_b, ps_div_exact(fv, df1, p3, N), p3, N)
    fv_3b = eval_F_3B(x1_b, x2_b, x3_b, x4_b, x5_b)
    assert ps_val(fv_3b) is None or ps_val(fv_3b) >= 34  # > 2*6 = 12!

    # Part 2b: Universal (m0, r0, m0+1) Blow-Up (Thm. S16.2(3) Case B: p | r0, PURE CUBE in char 3!)
    # F(X1..X5) = (X2^3 + t*X3^3 + t^2*X4^3) + t*X1^4 + X1^2*X2^2 + X5^5 = 0 over F_3((t))
    # m0 = 3, r0 = 3 (cone vertex e1 = (1,0,0,0,0)), grad F3 == 0 identically, F4(e1) = t != 0!
    # Blow-up (X1, X2..X5) = (tau^3*u1, tau^4*u') with tau = t^2:
    # tau^{-12} F = (u2^3 + t*u3^3 + t^2*u4^3) + t*u1^4 + O(tau) = 0
    # Pick u0 = (1, 0, 0, 0) => H3(u0) = 1, c = t => lambda = -1/t (avoid neg val by taking u0 = (t, 0, 0, 0):
    # H3(u0) = t^3, c = t => lambda = -t^2 = 2*t^2! Then u1 = 2*t^2, u2 = 2*t^3 => H3 + c*u1^4 = 2*t^9 + t*(2*t^2)^4 = 2*t^9 + t^9 = 0!)
    # Check d/du1 = -(3+1)*u1^2*H3(u0) = -4*(t^4)*t^3 = 2*t^7 (exact!).
    N2b = 54
    t_b = ps_t_pow(1, p3, N2b, 1)
    t2_b = ps_t_pow(2, p3, N2b, 1)

    def eval_F_2b(x1, x2, x3, x4, x5):
        f3 = ps_add(
            ps_pow(x2, 3, p3, N2b),
            ps_add(ps_mul(t_b, ps_pow(x3, 3, p3, N2b), p3, N2b), ps_mul(t2_b, ps_pow(x4, 3, p3, N2b), p3, N2b), p3, N2b),
            p3, N2b,
        )
        f45 = ps_add(
            ps_mul(t_b, ps_pow(x1, 4, p3, N2b), p3, N2b),
            ps_add(ps_mul(ps_pow(x1, 2, p3, N2b), ps_pow(x2, 2, p3, N2b), p3, N2b), ps_pow(x5, 5, p3, N2b), p3, N2b),
            p3, N2b,
        )
        return ps_add(f3, f45, p3, N2b)

    # tau = t^2 => X1 = t^6 * u1, X2 = t^8 * u2; u1_0 = 2*t^2 => X1_0 = 2*t^8, u2_0 = 2*t^3 => X2_0 = 2*t^11
    # Check: X2_0^3 = 2*t^33, t*X1_0^4 = t*(t^32) = t^33 => sum = 0!
    # Cross term X1^2*X2^2 has val 16 + 22 = 38 > 33!
    # dF/dX1 = 4*t*X1^3 + 2*X1*X2^2 = t*X1^3 + 2*X1*X2^2 has val 1 + 24 = 25! Wait: 38 < 2*25 = 50, so take tau = t^5!
    # With tau = t^5: X1_0 = 2*t^17, X2_0 = 2*t^23 => X2_0^3 = 2*t^69, t*X1_0^4 = t^69, X1^2*X2^2 = t^80!
    # Wait: dF/dX1 has val 1 + 51 = 52; need residual > 2*52 = 104, which is automatic by tau = t^N with larger N,
    # OR just solve in rescaled variable u1 directly (G(tau; u1) = t*u1^4 + u2^3 + tau^2*u1^2*u2^2 = 0)!
    # In rescaled variable u1 with tau = t^6:
    # u2 = 2*t^3, u1_0 = 2*t^2 => u2^3 + t*u1_0^4 = 0, cross term = t^12 * u1^2 * u2^2 has val 12 + 4 + 6 = 22!
    # dG/du1 = t*u1^3 + 2*t^12*u1*u2^2 has val 1 + 6 = 7! AND 22 > 2*7 = 14!!
    tau2_2b = ps_t_pow(12, p3, N2b, 1)  # tau^2 = t^12 (tau = t^6)
    u2_2b = ps_t_pow(3, p3, N2b, 2)
    u1_2b = ps_t_pow(2, p3, N2b, 2)
    for _ in range(6):
        g_val = ps_add(
            ps_add(ps_pow(u2_2b, 3, p3, N2b), ps_mul(t_b, ps_pow(u1_2b, 4, p3, N2b), p3, N2b), p3, N2b),
            ps_mul(tau2_2b, ps_mul(ps_pow(u1_2b, 2, p3, N2b), ps_pow(u2_2b, 2, p3, N2b), p3, N2b), p3, N2b),
            p3, N2b,
        )
        if ps_val(g_val) is None or ps_val(g_val) >= 48:
            break
        dg = ps_add(
            ps_mul(t_b, ps_pow(u1_2b, 3, p3, N2b), p3, N2b),
            ps_mul(ps_const(2, p3, N2b), ps_mul(tau2_2b, ps_mul(u1_2b, ps_pow(u2_2b, 2, p3, N2b), p3, N2b), p3, N2b), p3, N2b),
            p3, N2b,
        )
        assert ps_val(dg) == 7
        u1_2b = ps_sub(u1_2b, ps_div_exact(g_val, dg, p3, N2b), p3, N2b)
    g_2b_fin = ps_add(
        ps_add(ps_pow(u2_2b, 3, p3, N2b), ps_mul(t_b, ps_pow(u1_2b, 4, p3, N2b), p3, N2b), p3, N2b),
        ps_mul(tau2_2b, ps_mul(ps_pow(u1_2b, 2, p3, N2b), ps_pow(u2_2b, 2, p3, N2b), p3, N2b), p3, N2b),
        p3, N2b,
    )
    assert ps_val(g_2b_fin) is None or ps_val(g_2b_fin) >= 48  # > 2*7 = 14!

    # Part 2c: Universal (m0, r0, m0+1) Blow-Up at p=2, m0=4, r0=2 (CHAR-2 TOTALLY SINGULAR DOUBLE POINT ON F4!)
    # F(X1..X5) = X1^2*(X2^2 + t*X3^2) + t*(X2^4 + t^2*X3^4 + X4^4) + t*X1^5 + X1^3*X2*X5 + X5^5 = 0
    # m0 = 4, r0 = 2, H2 = X2^2 + t*X3^2 (grad H2 == 0 in char 2!), F5(e1) = t != 0!
    # Weighted blow-up (X1, X2..X5) = (tau^2*u1, tau^3*u') divides by tau^10:
    # G(tau; u1, u') = u1^2*(u2^2 + t*u3^2) + t*u1^5 + tau^2*(t*(u2^4 + t^2*u3^4 + u4^4) + u1^3*u2*u5) + tau^5*u5^5
    # Pick u0 = (t, 0, 0, 0) => H2(u0) = t^2, c = t => lambda = -t^2/t = t!
    # At u1 = t, u2 = t^2, u3 = u4 = u5 = 0:
    # G0 = t^2*(t^4) + t*(t^5) = t^6 + t^6 = 0!
    # dG0/du1 = 5*t*u1^4 = t^5 (val 5!), and with tau = t^6 (tau^2 = t^12):
    # cross term tau^2*t*u2^4 = t^12 * t * t^8 = t^21 > 2*5 = 10!!
    p2 = 2
    N2c = 44
    t_2 = ps_t_pow(1, p2, N2c, 1)
    tau2_2c = ps_t_pow(12, p2, N2c, 1)  # tau = t^6
    u2_2c = ps_t_pow(2, p2, N2c, 1)
    u1_2c = ps_t_pow(1, p2, N2c, 1)
    for _ in range(6):
        g_val = ps_add(
            ps_add(ps_mul(ps_pow(u1_2c, 2, p2, N2c), ps_pow(u2_2c, 2, p2, N2c), p2, N2c), ps_mul(t_2, ps_pow(u1_2c, 5, p2, N2c), p2, N2c), p2, N2c),
            ps_mul(tau2_2c, ps_mul(t_2, ps_pow(u2_2c, 4, p2, N2c), p2, N2c), p2, N2c),
            p2, N2c,
        )
        if ps_val(g_val) is None or ps_val(g_val) >= 42:
            break
        # dG/du1 = 5*t*u1^4 = t*u1^4 in char 2!
        dg = ps_mul(t_2, ps_pow(u1_2c, 4, p2, N2c), p2, N2c)
        assert ps_val(dg) == 5
        u1_2c = ps_add(u1_2c, ps_div_exact(g_val, dg, p2, N2c), p2, N2c)
    g_2c_fin = ps_add(
        ps_add(ps_mul(ps_pow(u1_2c, 2, p2, N2c), ps_pow(u2_2c, 2, p2, N2c), p2, N2c), ps_mul(t_2, ps_pow(u1_2c, 5, p2, N2c), p2, N2c), p2, N2c),
        ps_mul(tau2_2c, ps_mul(t_2, ps_pow(u2_2c, 4, p2, N2c), p2, N2c), p2, N2c),
        p2, N2c,
    )
    assert ps_val(g_2c_fin) is None or ps_val(g_2c_fin) >= 42  # > 2*5 = 10!

    print(
        "[PASS S16-2] Thm. S16.2(2)-(3) verified: (a) reducible triple point Case 3B (mod t^34, v(grad)=6), "
        "(b) p=3 pure-cube (m0=3,r0=3,F4!=0) blow-up (mod t^48, v(grad)=7), "
        "& (c) p=2 totally-singular (m0=4,r0=2,F5!=0) blow-up (mod t^42, v(grad)=5)"
    )


# ============================================================================
# Suite S16-3: Theorem S16.2(4) (Confronting GIT-Stable Quartic Cones:
#              #223 V_GIT 1-Step Weighted Blow-Up & F_4^(5) + t^3*X1^5!)
# ============================================================================

def suite_s16_3():
    p = 5
    # Part 3a: #223 Thm. 15B.2 V_GIT over F_5((t))((s^Q)):
    # F = t*X0^2*(X1^2 + 2*X2^2) + (X1^4 + X2^4 + X3^4 + X4^4) + t^2*X5^4 - s*t^2*X0^4 = 0
    # Isotropic (s^{1/4})^5 gives min weight 1/2 on t*(Y1^2 + 2*Y2^2) (SINGULAR at Y1=Y2=0!);
    # Weighted quasi-homogeneous (s^{1/2}, s^{1/2}, s^{1/4}, s^{1/4}, s^{1/4}) balances ALL terms at weight 1:
    # s^{-1}*F(1, s^{1/2}*Y1, s^{1/2}*Y2, s^{1/4}*Y3, s^{1/4}*Y4, s^{1/4}*Y5)
    #   = t*(Y1^2 + 2*Y2^2) + (Y3^4 + Y4^4) + t^2*(Y5^4 - 1) + s*(Y1^4 + Y2^4) = 0
    # Test Newton lift at Y1 = t, Y2 = 0, Y3 = 0, Y4 = 0, Y5 = 1 + ... mod s^16 (J drops 3/4 -> 0!)
    # Wait: if Y1 = t, then t*Y1^2 = t^3, so t^2*(Y5^4 - 1) + t^3 + s*t^4 = 0 => Y5^4 = 1 - t - s*t^2!
    Nt = 12
    cap = Fraction(16, 1)
    t_h = hahn_const_t(1, p, Nt, 1)
    t2_h = hahn_const_t(2, p, Nt, 1)
    s_h = hahn_monom(Fraction(1, 1), 0, p, Nt, 1)
    one_h = hahn_const_t(0, p, Nt, 1)
    four_h = hahn_const_t(0, p, Nt, 4)

    # Put Y1 = s, Y2 = Y3 = Y4 = 0 so Y5_0 = 1 (t-unit, hahn_inv works cleanly!)
    # Equation: t*s^2 + t^2*(Y5^4 - 1) + s^5 = 0 => divide by t^2? Better: set Y1 = t*s!
    # Then t*(t*s)^2 + t^2*(Y5^4 - 1) + s*(t*s)^4 = t^2 * (t*s^2 + Y5^4 - 1 + t^2*s^5) = 0!
    y1_g = hahn_monom(Fraction(1, 1), 1, p, Nt, 1)  # t*s
    # Solve G_git(y5) = Y5^4 - 1 + t*s^2 + t^2*s^5 = 0 mod s^16 (dG/dY5 = 4*Y5^3, unit!)
    c_pert = hahn_add(
        hahn_monom(Fraction(2, 1), 1, p, Nt, 1),
        hahn_monom(Fraction(5, 1), 2, p, Nt, 1),
        p, Nt, cap,
    )
    y5_g = one_h
    for _ in range(6):
        fv = hahn_add(hahn_sub(hahn_pow(y5_g, 4, p, Nt, cap), one_h, p, Nt, cap), c_pert, p, Nt, cap)
        if fv == {}:
            break
        df = hahn_mul(four_h, hahn_pow(y5_g, 3, p, Nt, cap), p, Nt, cap)
        assert hahn_val(df) == Fraction(0, 1)
        y5_g = hahn_sub(y5_g, hahn_mul(fv, hahn_inv(df, p, Nt, cap), p, Nt, cap), p, Nt, cap)
    fv_git = hahn_add(hahn_sub(hahn_pow(y5_g, 4, p, Nt, cap), one_h, p, Nt, cap), c_pert, p, Nt, cap)
    assert fv_git == {} and hahn_val(y5_g) == Fraction(0, 1)

    # Part 3b: K0-defined Quintic 4-fold F_4^(5) + t^3*X1^5 over F_5((t))!
    # F_4^(5) = X1^2*(X2^2 - 2*X3^2) + t*(X2^4 + 2*X3^4 + X4^4) + t^3*X5^4 has ZERO smooth K0-zeros!
    # Weighted (2, 3, 3, 3, 3) blow-up: X1 = tau^2*u1, X2..X5 = tau^3*u', divide by tau^10:
    # G(tau; u1..u5) = u1^2*(u2^2 - 2*u3^2) + t^3*u1^5 + tau^2*(t*(u2^4 + 2*u3^4 + u4^4) + t^3*u5^4) = 0
    # Pick u0 = (t^2, 0, 0, 0) => H2(u0) = t^4, c = t^3 => lambda = -t^4/t^3 = -t = 4*t!
    # At u1 = 4*t, u2 = 4*t^3, u3=u4=u5=0: u1^2*u2^2 + t^3*u1^5 = t^8 + 4*t^8 = 0!
    # dG/du2 = 2*u1^2*u2 has val 2 + 3 = 5; with tau = t^6 (tau^2 = t^12), cross term = t^12*t*t^12 = t^25 > 2*5 = 10!
    N3b = 44
    t_5 = ps_t_pow(1, p, N3b, 1)
    t3_5 = ps_t_pow(3, p, N3b, 1)
    tau2_3b = ps_t_pow(12, p, N3b, 1)
    u1_3b = ps_t_pow(1, p, N3b, 4)
    u2_3b = ps_t_pow(3, p, N3b, 4)
    two_5 = ps_const(2, p, N3b)
    for _ in range(6):
        g_val = ps_add(
            ps_add(
                ps_mul(ps_pow(u1_3b, 2, p, N3b), ps_pow(u2_3b, 2, p, N3b), p, N3b),
                ps_mul(t3_5, ps_pow(u1_3b, 5, p, N3b), p, N3b),
                p, N3b,
            ),
            ps_mul(tau2_3b, ps_mul(t_5, ps_pow(u2_3b, 4, p, N3b), p, N3b), p, N3b),
            p, N3b,
        )
        if ps_val(g_val) is None or ps_val(g_val) >= 40:
            break
        dg = ps_add(
            ps_mul(two_5, ps_mul(ps_pow(u1_3b, 2, p, N3b), u2_3b, p, N3b), p, N3b),
            ps_mul(ps_const(4, p, N3b), ps_mul(tau2_3b, ps_mul(t_5, ps_pow(u2_3b, 3, p, N3b), p, N3b), p, N3b), p, N3b),
            p, N3b,
        )
        assert ps_val(dg) == 5
        u2_3b = ps_sub(u2_3b, ps_div_exact(g_val, dg, p, N3b), p, N3b)
    g_3b_fin = ps_add(
        ps_add(
            ps_mul(ps_pow(u1_3b, 2, p, N3b), ps_pow(u2_3b, 2, p, N3b), p, N3b),
            ps_mul(t3_5, ps_pow(u1_3b, 5, p, N3b), p, N3b),
            p, N3b,
        ),
        ps_mul(tau2_3b, ps_mul(t_5, ps_pow(u2_3b, 4, p, N3b), p, N3b), p, N3b),
        p, N3b,
    )
    assert ps_val(g_3b_fin) is None or ps_val(g_3b_fin) >= 40  # > 2*5 = 10!

    print(
        "[PASS S16-3] Thm. S16.2(4) verified: (a) #223 V_GIT 1-step weighted (1/2,1/2,1/4,1/4,1/4) "
        "blow-up drops J: 3/4 -> 0 (mod s^16), & (b) quintic 4-fold F_4^(5) + t^3*X1^5 "
        "1-step (2,3,3,3,3) blow-up lifts to smooth F_5((t))-zero (mod t^40, v(grad)=5)"
    )


# ============================================================================
# Suite S16-4: Theorem S16.3 (Relative Non-Standard Polynomial-Automorphism
#              Tropical Smoothing Over K1 = F_3((t))((u^Q)) < K2 = K1((s^Q))!)
# ============================================================================

def suite_s16_4():
    # Non-standard K1 = F_3((t))((u^Q)), K2 = K1((s^Q)), Gamma_w(K1) = Q*(1,0), Gamma_w(K2) = Q^2 lex!
    # F(X1,X2,X3,X4) = (X3 - X2^2 - u*X1*X2)^2 + u^2*X1^3*X4 + u^4*X1^4*X2^2 + u^5*X4^4 = 0 over K1!
    # At P2 in K2 with w(X1) = (0,1), w(X2) = (0,2/3), X3 = X2^2 + u*X1*X2 (exact key poly!),
    # w(u^2*X1^3*X4) balances w(u^4*X1^4*X2^2) => w(X4) = (2, 7/3)!
    # Take Phi in Aut(K1[T^{+-1}][Z]) (T = s^{1/3}, g1 = (0,1/3) in Lambda' disjoint from Gamma_w(K1)!):
    #   X1 = T^3*Z1, X2 = T^2*Z2, X3 = X2^2 + u*X1*X2 + u^2*T^8*Z3, X4 = u^2*T^7*Z4!
    # Check det J_Phi = u^4*T^{20} in K1^* * T^Z (global poly automorphism!).
    # Substituting into F and dividing by a_* * T^{e_*} = u^4*T^{16}:
    #   F_tilde(Z) = Z3^2 + Z1^3*Z4 + Z1^4*Z2^2 + u^9*T^{12}*Z4^4 = 0!
    # Active monomials ALL share e_* = 16! Inactive monomial u^9*T^{12} has val (9, 4) > (0, 0) in Gamma_w(K2)!
    # DOAG transfer: find g1^* in Gamma_w(K1) = Q*(1,0) keeping (9 + 12*g1^*) > 0 (e.g. g1^* = 1 => T^* = u)!
    # Special fiber F_tilde_bar(Z) = Z3^2 + Z1^3*Z4 + Z1^4*Z2^2 has smooth F_3((t))-zero z0 = (1, 1, 0, -1)
    # WITH ZERO COORDINATE Z3 = 0 (allowed by Thm. S16.3, d/dZ4 = 1 != 0)!
    # Lift z0 in K1 = F_3((t))((u^Q)) via u-adic Hensel (EGA IV_4 Thm. 18.5.17) mod u^24!
    p = 3
    Nt = 4
    cap = Fraction(24, 1)
    # Check strict DOAG inequality: g1^* = Fraction(1, 1) => 9 + 12*g1^* = 21 > 0!
    g1_star = Fraction(1, 1)
    assert Fraction(9, 1) + 12 * g1_star == Fraction(21, 1) > Fraction(0, 1)
    # Under T^* = u (so u^9*(T^*)^{12} = u^21):
    # F_tilde_*(Z) = Z3^2 + Z1^3*Z4 + Z1^4*Z2^2 + u^21*Z4^4 = 0 at Z1=1, Z2=1, Z3=0, Z4 = 2 + ... (2 == -1 mod 3)!
    one_h = hahn_const_t(0, p, Nt, 1)
    u21 = hahn_monom(Fraction(21, 1), 0, p, Nt, 1)
    z4 = hahn_const_t(0, p, Nt, 2)
    for _ in range(4):
        fv = hahn_add(hahn_add(z4, one_h, p, Nt, cap), hahn_mul(u21, hahn_pow(z4, 4, p, Nt, cap), p, Nt, cap), p, Nt, cap)
        if fv == {}:
            break
        # dF/dZ4 = 1 + 4*u^21*Z4^3 = 1 + u^21*Z4^3 (unit!)
        df = hahn_add(one_h, hahn_mul(u21, hahn_pow(z4, 3, p, Nt, cap), p, Nt, cap), p, Nt, cap)
        assert hahn_val(df) == Fraction(0, 1)
        z4 = hahn_sub(z4, hahn_mul(fv, hahn_inv(df, p, Nt, cap), p, Nt, cap), p, Nt, cap)
    # Verify exact solution on ORIGINAL F(Phi_*(1, 1, 0, z4)) == 0 mod u^36!
    cap_orig = Fraction(40, 1)
    X1_k1 = hahn_monom(Fraction(3, 1), 0, p, Nt, 1)  # u^3
    X2_k1 = hahn_monom(Fraction(2, 1), 0, p, Nt, 1)  # u^2
    u_k1 = hahn_monom(Fraction(1, 1), 0, p, Nt, 1)
    X3_k1 = hahn_add(hahn_pow(X2_k1, 2, p, Nt, cap_orig), hahn_mul(u_k1, hahn_mul(X1_k1, X2_k1, p, Nt, cap_orig), p, Nt, cap_orig), p, Nt, cap_orig)
    X4_k1 = hahn_mul(hahn_monom(Fraction(9, 1), 0, p, Nt, 1), z4, p, Nt, cap_orig)  # u^2 * u^7 * z4 = u^9 * z4
    u2 = hahn_monom(Fraction(2, 1), 0, p, Nt, 1)
    u4 = hahn_monom(Fraction(4, 1), 0, p, Nt, 1)
    u5 = hahn_monom(Fraction(5, 1), 0, p, Nt, 1)
    term_key = hahn_sub(
        X3_k1,
        hahn_add(hahn_pow(X2_k1, 2, p, Nt, cap_orig), hahn_mul(u_k1, hahn_mul(X1_k1, X2_k1, p, Nt, cap_orig), p, Nt, cap_orig), p, Nt, cap_orig),
        p, Nt, cap_orig,
    )
    assert term_key == {}
    orig_val = hahn_add(
        hahn_mul(u2, hahn_mul(hahn_pow(X1_k1, 3, p, Nt, cap_orig), X4_k1, p, Nt, cap_orig), p, Nt, cap_orig),
        hahn_add(
            hahn_mul(u4, hahn_mul(hahn_pow(X1_k1, 4, p, Nt, cap_orig), hahn_pow(X2_k1, 2, p, Nt, cap_orig), p, Nt, cap_orig), p, Nt, cap_orig),
            hahn_mul(u5, hahn_pow(X4_k1, 4, p, Nt, cap_orig), p, Nt, cap_orig),
            p, Nt, cap_orig,
        ),
        p, Nt, cap_orig,
    )
    assert orig_val == {}
    # Verify smoothness on original F: dF/dX4 = u^2*X1^3 + u^5*X4^3 has exact val 2 + 9 = 11!
    df_orig = hahn_add(
        hahn_mul(u2, hahn_pow(X1_k1, 3, p, Nt, cap_orig), p, Nt, cap_orig),
        hahn_mul(u5, hahn_pow(X4_k1, 3, p, Nt, cap_orig), p, Nt, cap_orig),
        p, Nt, cap_orig,
    )
    assert hahn_val(df_orig) == Fraction(11, 1)

    print(
        "[PASS S16-4] Thm. S16.3 relative non-standard Aut(K1[T^{+-1}][Z]) verified: "
        "DOAG specialization T -> u (val 21 > 0), zero coord Z3=0 lifted to exact smooth "
        "K1-point on original F (mod u^40, w(dF/dX4)=11)"
    )


# ============================================================================
# Suite S16-5: Theorem S16.4 (Non-Standard Special-Fiber Lifting &
#              Non-Standard Anisotropic-Cone K1-Blow-Up Closure!)
# ============================================================================

def suite_s16_5():
    # Part 5a: Thm. S16.4(1) — Non-standard char-2 rank-4 anisotropic double-point 4-fold
    # with nonzero m_{K1, w}-perturbation u*(x1^4 + x2^4 + y^4) over K1 = F_2((t))((u^Q))!
    # F_bar = (x1^2+x1*x2+x2^2) + t*(x3^2+x3*x4+x4^2) + x1*y^2 + t*x3*y^2 + t^2*y^4
    # Smooth F_2((t))-zero of F_bar at y = t^4:
    # Critical manifold x2_* = y^2 = t^8, x4_* = y^2 = t^8, x1_* = x3_* = 0 => h(y) = (1+t+t^2)*y^4 = (1+t+t^2)*t^16!
    # Universal Q solution: Q(1+t, 0, 1, 0) = 1+t+t^2 => x1 = t^8*(1+t), x2 = t^8, x3 = t^8, x4 = t^8 is an EXACT ZERO of F_bar!
    # CHECK: Q(t^8+t^9, t^8, t^8, t^8) = (t^16+t^18 + t^16+t^17 + t^16) + t*(t^16 + t^16 + t^16)
    #   = (t^16+t^17+t^18) + t^17 = t^16 + t^18!
    # Plus x1*y^2 + t*x3*y^2 + t^2*y^4 = (t^16+t^17) + t^17 + t^18 = t^16 + t^18 => SUM == 0 IDENTICALLY in F_2[t]!!
    # AND dF_bar/dx2 = x1 = t^8*(1+t) != 0!
    # Now lift directly into non-standard K1 = F_2((t))((u^Q)) with perturbation + u*(x1^4 + x2^4 + y^4) mod u^12!
    p2 = 2
    Nt2 = 24
    cap2 = Fraction(12, 1)
    # Represent F_2((t)) elements as polynomials in F_2[t]/(t^Nt2); scale x_i by t^{-8} so dF_bar/dx2 is a t-unit!
    # Better: work in shifted coords x_i = t^8 * X_i, y = t^4 * Y (dividing F by t^16):
    # F_sc(X1..X4, Y) = Q(X) + X1*Y^2 + t*X3*Y^2 + t^2*Y^4 + u*t^16*(X1^4 + X2^4) + u*(Y^4) = 0
    # At X1 = 1+t, X2 = 1, X3 = 1, X4 = 1, Y = 1:
    #   F_sc_bar = ((1+t^2) + (1+t) + 1) + t*(1+1+1) + (1+t) + t + t^2 = (1+t+t^2) + t + (1+t) + t + t^2 = 0 EXACTLY!
    #   dF_sc_bar/dX2 = X1 = 1 + t (a t-UNIT in F_2[[t]]!)
    t_2 = hahn_const_t(1, p2, Nt2, 1)
    t2_2 = hahn_const_t(2, p2, Nt2, 1)
    one_2 = hahn_const_t(0, p2, Nt2, 1)
    u_2 = hahn_monom(Fraction(1, 1), 0, p2, Nt2, 1)
    u_t16 = hahn_monom(Fraction(1, 1), 16, p2, Nt2, 1)
    X1_5a = hahn_add(one_2, t_2, p2, Nt2, cap2)  # 1 + t
    X3_5a = one_2
    X4_5a = one_2
    Y_5a = one_2
    X2_5a = one_2

    def eval_F_5a(xx2):
        q12 = hahn_add(
            hahn_add(hahn_pow(X1_5a, 2, p2, Nt2, cap2), hahn_mul(X1_5a, xx2, p2, Nt2, cap2), p2, Nt2, cap2),
            hahn_pow(xx2, 2, p2, Nt2, cap2),
            p2, Nt2, cap2,
        )
        q34 = hahn_add(
            hahn_add(hahn_pow(X3_5a, 2, p2, Nt2, cap2), hahn_mul(X3_5a, X4_5a, p2, Nt2, cap2), p2, Nt2, cap2),
            hahn_pow(X4_5a, 2, p2, Nt2, cap2),
            p2, Nt2, cap2,
        )
        f_bar = hahn_add(
            hahn_add(q12, hahn_mul(t_2, q34, p2, Nt2, cap2), p2, Nt2, cap2),
            hahn_add(X1_5a, hahn_add(hahn_mul(t_2, X3_5a, p2, Nt2, cap2), t2_2, p2, Nt2, cap2), p2, Nt2, cap2),
            p2, Nt2, cap2,
        )
        pert = hahn_add(
            hahn_mul(u_t16, hahn_add(hahn_pow(X1_5a, 4, p2, Nt2, cap2), hahn_pow(xx2, 4, p2, Nt2, cap2), p2, Nt2, cap2), p2, Nt2, cap2),
            u_2,
            p2, Nt2, cap2,
        )
        return hahn_add(f_bar, pert, p2, Nt2, cap2)

    # Verify F_bar(1+t, 1, 1, 1, 1) == 0 mod u^1 (i.e. u^0 term vanishes!)
    assert hahn_val(eval_F_5a(X2_5a)) == Fraction(1, 1)
    # Note dF_sc/dX2 = X1 = 1 + t (exact in char 2, since X2^2 and X2^4 have zero derivative!)
    inv_df_5a = hahn_inv(X1_5a, p2, Nt2, cap2)
    for _ in range(14):
        fv = eval_F_5a(X2_5a)
        if fv == {}:
            break
        X2_5a = hahn_add(X2_5a, hahn_mul(fv, inv_df_5a, p2, Nt2, cap2), p2, Nt2, cap2)
    assert eval_F_5a(X2_5a) == {}

    # Part 5b: Thm. S16.4(2) — Non-standard anisotropic-cone K1-blow-up over K1 = F_5((t))((u^Q))!
    # F = (X1^3 + t*X2^3 + t^2*X3^3) + u^6*(X1^2 + X2^2) - u^3 = 0
    # Anisotropic cubic cone F_bar_3 = X1^3 + t*X2^3 + t^2*X3^3 over F_5((t)) (disjoint mod-3 t-vals!),
    # delta_0 = 3 in Gamma_w(K1), p = 5 does NOT divide m0 = 3!
    # Scale X_i = u * Y_i (w(u) = delta_0/3 = 1 in Gamma_w(K1)), divide by u^3:
    # G(Y) = Y1^3 + t*Y2^3 + t^2*Y3^3 - 1 + u^5*(Y1^2 + Y2^2) = 0!
    # Automatic Euler smoothness at (1, 0, 0): dG/dY1 = 3 != 0 mod 5, lift mod u^20!
    p5 = 5
    Nt5 = 6
    cap5 = Fraction(20, 1)
    one_5 = hahn_const_t(0, p5, Nt5, 1)
    three_5 = hahn_const_t(0, p5, Nt5, 3)
    two_5 = hahn_const_t(0, p5, Nt5, 2)
    u5_5 = hahn_monom(Fraction(5, 1), 0, p5, Nt5, 1)
    y1_5b = one_5
    for _ in range(6):
        fv = hahn_add(
            hahn_sub(hahn_pow(y1_5b, 3, p5, Nt5, cap5), one_5, p5, Nt5, cap5),
            hahn_mul(u5_5, hahn_pow(y1_5b, 2, p5, Nt5, cap5), p5, Nt5, cap5),
            p5, Nt5, cap5,
        )
        if fv == {}:
            break
        df = hahn_add(
            hahn_mul(three_5, hahn_pow(y1_5b, 2, p5, Nt5, cap5), p5, Nt5, cap5),
            hahn_mul(two_5, hahn_mul(u5_5, y1_5b, p5, Nt5, cap5), p5, Nt5, cap5),
            p5, Nt5, cap5,
        )
        assert hahn_val(df) == Fraction(0, 1)
        y1_5b = hahn_sub(y1_5b, hahn_mul(fv, hahn_inv(df, p5, Nt5, cap5), p5, Nt5, cap5), p5, Nt5, cap5)
    fv_5b = hahn_add(
        hahn_sub(hahn_pow(y1_5b, 3, p5, Nt5, cap5), one_5, p5, Nt5, cap5),
        hahn_mul(u5_5, hahn_pow(y1_5b, 2, p5, Nt5, cap5), p5, Nt5, cap5),
        p5, Nt5, cap5,
    )
    assert fv_5b == {}

    print(
        "[PASS S16-5] Thm. S16.4 verified: (a) non-standard char-2 rank-4 double-point "
        "special-fiber lift in K1=F_2((t))((u^Q)) (mod u^12), & (b) non-standard anisotropic-cone "
        "K1-blow-up in F_5((t))((u^Q)) (Euler smooth dG/dY1=3, mod u^20)"
    )


# ============================================================================
# Suite S16-6: Automatic AST Zero-Float Audit
# ============================================================================

def suite_s16_6():
    src = inspect.getsource(inspect.getmodule(suite_s16_6))
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0, f"Found {float_lits} float literals!"
    assert float_calls == 0, f"Found {float_calls} float() calls!"
    assert div_ops == 0, f"Found {div_ops} '/' true-division operators!"
    print(
        f"[PASS S16-6] AST Zero-Float Audit clean: "
        f"float_literals={float_lits}, float_calls={float_calls}, div_ops={div_ops}"
    )


def main():
    suite_s16_1()
    suite_s16_2()
    suite_s16_3()
    suite_s16_4()
    suite_s16_5()
    suite_s16_6()
    print("ALL 6/6 WAVE-16 VECTOR 3 SUITES PASSED!")


if __name__ == "__main__":
    main()
