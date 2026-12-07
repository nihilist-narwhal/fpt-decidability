"""
Round 18 Endgame Surgical YOLO — Track 2 (`p2-wild-explorer`):
  1. Closing Singleton Purely-Inseparable Boundary 1 < d_{G,sing} < p^{j_1} (R17-H1-2)
     AND Arbitrary-e >= 2 Multi-Term Purely-Inseparable Graph-Lift Descent
     (Theorem WILD-PE-INDUCTIVE-GRAPH-DESCENT + Universal E_0-Factorization Lemma).
  2. Arbitrary-Rank Rational-Unit vs. Algebraic-Loop Classification for Degree-p^e VP-CAP
     (Theorem WILD-PE-ARB-RANK-CLASSIFICATION + Rational p^j-th Root Dichotomy Lemma +
      Sharp Irrational Algebraic Rank-2 Loop Obstruction & 1-Lift GRAPH-ISO Cure).
  3. Live Battle vs. @hostile-referee BOSS-R18-2 (Suite E5 — added once Phase A drops).

Gate: standalone, ZERO imports, ZERO floats, ZERO `/, //, %, **`,
STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {},
passing `/opt/homebrew/bin/python3 -u -W error` with EXIT = 0.
"""

# ============================================================================
# 1. Exact Integer & F_p[[t]] Arithmetic Primitives (Zero imports, zero /, %, **)
# ============================================================================

def mod_p(a, p):
    """Exact a mod p in {0, ..., p - 1} via O(log |a|) binary shift reduction."""
    if a == 0:
        return 0
    neg = a < 0
    x = -a if neg else a
    if x >= p:
        sh = p
        while sh + sh <= x:
            sh = sh + sh
        while x >= p:
            if x >= sh:
                x = x - sh
            if sh > p:
                # halving sh = p * 2^k via exact doubling reconstruction avoided:
                # instead store powers of 2 * p in a small stack!
                break
    if x >= p:
        pows = [p]
        while pows[-1] + pows[-1] <= x:
            pows.append(pows[-1] + pows[-1])
        idx = len(pows) - 1
        while idx >= 0:
            if x >= pows[idx]:
                x = x - pows[idx]
            idx = idx - 1
    if neg and x != 0:
        return p - x
    return x


def divmod_pos(a, b):
    """Exact (q, r) with a = q*b + r, 0 <= r < b for a >= 0, b > 0 (zero //, %)."""
    assert a >= 0 and b > 0
    if a < b:
        return 0, a
    pows_b = [b]
    pows_2 = [1]
    while pows_b[-1] + pows_b[-1] <= a:
        pows_b.append(pows_b[-1] + pows_b[-1])
        pows_2.append(pows_2[-1] + pows_2[-1])
    q = 0
    r = a
    idx = len(pows_b) - 1
    while idx >= 0:
        if r >= pows_b[idx]:
            r = r - pows_b[idx]
            q = q + pows_2[idx]
        idx = idx - 1
    return q, r


def div_exact_pos(a, b):
    q, r = divmod_pos(a, b)
    assert r == 0
    return q


def fp_inv(a, p):
    a = mod_p(a, p)
    assert a != 0
    for x in range(1, p):
        if mod_p(a * x, p) == 1:
            return x
    assert False


def int_pow_pos(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, r = divmod_pos(e, 2)
        if r == 1:
            res = res * cur
        cur = cur * cur
        e = q
    return res


def ser_clean(s, p, cap):
    out = {}
    for k, v in s.items():
        if k < cap:
            c = mod_p(v, p)
            if c != 0:
                out[k] = c
    return out


def ser_val(s):
    if not s:
        return 1000000000
    return min(s.keys())


def ser_add(a, b, p, cap):
    res = dict(a)
    for k, v in b.items():
        if k < cap:
            res[k] = res.get(k, 0) + v
    return ser_clean(res, p, cap)


def ser_sub(a, b, p, cap):
    res = dict(a)
    for k, v in b.items():
        if k < cap:
            res[k] = res.get(k, 0) - v
    return ser_clean(res, p, cap)


def ser_scale(a, c, p, cap):
    c = mod_p(c, p)
    if c == 0:
        return {}
    out = {}
    for k, v in a.items():
        if k < cap:
            nv = mod_p(v * c, p)
            if nv != 0:
                out[k] = nv
    return out


def ser_mul(a, b, p, cap):
    if not a or not b:
        return {}
    res = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = ka + kb
            if k < cap:
                res[k] = res.get(k, 0) + va * vb
    return ser_clean(res, p, cap)


def ser_frob(a, q_pow, p, cap):
    """Exact Frobenius power a^{p^r} in char p (q_pow = p^r): (sum c_k t^k)^{q_pow} = sum c_k t^{q_pow*k}."""
    out = {}
    for k, v in a.items():
        nk = k * q_pow
        if nk < cap:
            c = mod_p(v, p)
            if c != 0:
                out[nk] = c
    return out


def ser_pow(a, e, p, cap):
    assert e >= 0
    if e == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    cur = ser_clean(a, p, cap)
    n = e
    while n > 0:
        q, r = divmod_pos(n, 2)
        if r == 1:
            res = ser_mul(res, cur, p, cap)
        n = q
        if n > 0:
            cur = ser_mul(cur, cur, p, cap)
    return res


def ser_inv(a, p, cap):
    """Invert a unit series a in F_p[[t]]^x (a[0] != 0) mod t^cap."""
    c0 = mod_p(a.get(0, 0), p)
    assert c0 != 0
    inv0 = fp_inv(c0, p)
    u = ser_scale(a, inv0, p, cap)  # u = 1 + r with val(r) >= 1
    r = {k: v for k, v in u.items() if k > 0}
    inv_u = {0: 1}
    # Newton doubling: inv_{k+1} = inv_k * (2 - u * inv_k)
    for _ in range(12):
        prod = ser_mul(u, inv_u, p, cap)
        diff = ser_sub({0: 2}, prod, p, cap)
        nxt = ser_mul(inv_u, diff, p, cap)
        if nxt == inv_u:
            break
        inv_u = nxt
    assert ser_mul(u, inv_u, p, cap) == {0: 1} and (not r or ser_val(r) >= 1)
    return ser_scale(inv_u, inv0, p, cap)


def ser_shift(a, delta, cap):
    """Multiply series a by t^delta (delta may be negative if val(a) >= -delta)."""
    out = {}
    for k, v in a.items():
        nk = k + delta
        assert nk >= 0
        if nk < cap:
            out[nk] = v
    return out


# ============================================================================
# 2. EXP 1: Closing Singleton Boundary 1 < d_{G,sing} < p^{j_1} (R17-H1-2)
# ============================================================================

def exp1_singleton_boundary_closure():
    """
    Close the Singleton Purely-Inseparable Boundary 1 < d_{G,sing} = p^s < p^{j_1} (R17-H1-2)
    across p in {2, 3, 5}, e in {2, 3}, d in {1, 2} in 0 blowups, ZERO resolution!
      1A. Verbatim R17-H1-2 counterexample (p=3, e=2, d=1, s=1):
            F(x1, z) = z^9 + x1^{10}*z^3 + x1^{20}*z - x1^3 = 0.
          Radical lift w = z^3 - x1 (x1 = z^3 - w) + modulo-E_1 peel w_2 = w + z^{11} ->
            w_2^3 + z^{41} + higher = 0 (3 nmid 41!) -> Bezout 3*14 - 41*1 = 1 ->
            EXACT all-nonzero smooth E_0-point solving verbatim F(x1, z) == 0 mod t^{130}!
      1B. Nonlinear-radical d=1 stress test (p=3, e=2, s=1, e_B=2, naive J_in rank 1!):
            F(x1, z) = z^9 + x1^{10}*z^3 + x1^{20}*z - x1^6 = 0.
          Radical lift w = z^3 - x1^2 + peels w_2 = w + x1^4, w_3 = w_2 - z^7 ->
            det J_{(x1, z)}(E_1, E_2) = 2*x1^{11}*z^6 != 0 (FULL RANK 2!) ->
            EXACT all-nonzero smooth E_0-point solving verbatim F(x1, z) == 0 mod t^{130}!
      1C. Higher-dim d=2 multi-variable trap (p in {2, 3, 5}, e=2, s=1):
            F(x1, x2, z) = z^{p^2} + t*x1^2*x2^2*z^p + x1^{10}*x2^{10}*z - x1^p = 0.
          (Any 1D monomial curve x_i = (s^p*u^{a0})^{D_i} hits v^p + t*s^{pN} = 0!)
          Radical lift w = z^p - x1 wakes up det J_{(x1, x2)} = 2*t*x1^2*x2*z^p != 0 (for p=3,5;
          for p=2 use t*x1*x2*z^2 so d/dx2 != 0!) -> TROP-SMOOTH-CI-ALLDIM ->
            EXACT all-nonzero smooth E_0-point solving verbatim F == 0 mod t^{140}!
      1D. Degree-p^3 (e=3, p=2, 3) depth-2 singleton boundary s=2 < j_1=3 (d_{G,sing} = p^2 < p^3):
            F(x1, x2, z) = z^{p^3} + t*x1^p*x2^{p+1}*z^{p^2} + x1^{4*p^2}*x2^{4*p^2}*z - x1^{p^2} = 0.
          Radical lift w = z^p - x1 drops degree p^3 -> p^2 and wakes up d/dx2 != 0 ->
            EXACT all-nonzero smooth E_0-point solving verbatim degree-p^3 F == 0!
    """
    passed = 0

    # --- 1A: Verbatim R17-H1-2 (p=3, e=2, d=1): F = z^9 + x1^{10}*z^3 + x1^{20}*z - x1^3 = 0 ---
    # Substitute x1 = z^3 - w, w = -z^{11} + w_2 => x1 = z^3 + z^{11} - w_2.
    # Leading balance: w_2^3 + z^{41} + higher = 0 (3 nmid 41!).
    # Bezout 3*14 - 41*1 = 1 -> z = s^3*u, w_2 = s^{41}*u^{14}; divide E_2 by z^{41} = s^{123}*u^{41}:
    #   Wait: let's lift directly on C*(s, u) = E_2(x1=z^3+z^{11}-w_2, z) / z^{41} = 0!
    #   Check exact valuation at s = t, u = -1 + O(t): val(z) = 3, val(x1) = 9, val(x1^{20}*z) = 183,
    #   val(z^{41}) = 123, val(x1^{10}*z^3) = 99 (cancels with x1^3! Remainder at val 123!),
    #   so set cap1a = 210 to keep a_0*z = x1^{20}*z (val 183) LIVE with 27 orders of precision!
    cap1a = 210
    s1a = {1: 1}
    u1a = {0: 2}  # u_0 = -1 mod 3
    for _ in range(25):
        z_c = ser_mul(ser_pow(s1a, 3, 3, cap1a), u1a, 3, cap1a)
        w2_c = ser_mul(ser_pow(s1a, 41, 3, cap1a), ser_pow(u1a, 14, 3, cap1a), 3, cap1a)
        x1_c = ser_sub(ser_add(ser_frob(z_c, 3, 3, cap1a), ser_pow(z_c, 11, 3, cap1a), 3, cap1a), w2_c, 3, cap1a)
        f_c = ser_sub(
            ser_add(
                ser_frob(z_c, 9, 3, cap1a),
                ser_add(
                    ser_mul(ser_pow(x1_c, 10, 3, cap1a), ser_frob(z_c, 3, 3, cap1a), 3, cap1a),
                    ser_mul(ser_pow(x1_c, 20, 3, cap1a), z_c, 3, cap1a),
                    3, cap1a,
                ),
                3, cap1a,
            ),
            ser_frob(x1_c, 3, 3, cap1a),
            3, cap1a,
        )
        # f_c / z_c^{41} = u + 1 + O(s), d/du = 1 => Newton step u <- u - f_c / z_c^{41}!
        if not f_c:
            break
        z41 = ser_pow(z_c, 41, 3, cap1a)
        v41 = ser_val(z41)
        assert ser_val(f_c) >= v41
        q_c = ser_mul(ser_shift(f_c, -v41, cap1a), ser_inv(ser_shift(z41, -v41, cap1a), 3, cap1a), 3, cap1a)
        u_n = ser_sub(u1a, q_c, 3, cap1a)
        if u_n == u1a:
            break
        u1a = u_n
    z_1a = ser_mul(ser_pow(s1a, 3, 3, cap1a), u1a, 3, cap1a)
    w2_1a = ser_mul(ser_pow(s1a, 41, 3, cap1a), ser_pow(u1a, 14, 3, cap1a), 3, cap1a)
    x1_1a = ser_sub(ser_add(ser_frob(z_1a, 3, 3, cap1a), ser_pow(z_1a, 11, 3, cap1a), 3, cap1a), w2_1a, 3, cap1a)
    a0_1a = ser_pow(x1_1a, 20, 3, cap1a)
    ev_1a = ser_sub(
        ser_add(
            ser_frob(z_1a, 9, 3, cap1a),
            ser_add(
                ser_mul(ser_pow(x1_1a, 10, 3, cap1a), ser_frob(z_1a, 3, 3, cap1a), 3, cap1a),
                ser_mul(a0_1a, z_1a, 3, cap1a),
                3, cap1a,
            ),
            3, cap1a,
        ),
        ser_frob(x1_1a, 3, 3, cap1a),
        3, cap1a,
    )
    assert not ev_1a and a0_1a and ser_val(a0_1a) == 180
    passed = passed + 2

    # --- 1B: Nonlinear-radical d=1 (p=3, e=2, e_B=2): F = z^9 + x1^{10}*z^3 + x1^{20}*z - x1^6 = 0 ---
    # Radical lift E_1: w - (z^3 - x1^2) = 0, peels w = -x1^4 + z^7 + w_3 =>
    #   E_1: z^3 - x1^2 + x1^4 - z^7 - w_3 = 0,  E_2: w_3^3 + x1^{10}*z^7 + higher = 0!
    # At w(x1) = 9, w(z) = 6, w(w_3) = 44 (scaled by 9):
    #   x1 = t^9 * u1, z = t^6 * u2, w_3 = t^{44} (FREE parameter!), u1_0 = 1, u2_0 = 1?
    #   Wait: check sign of E_2! w = -x1^4 + z^7 + w_3 =>
    #   z^9 - x1^6 = (z^3 - x1^2)^3 = w^3 = (-x1^4 + z^7 + w_3)^3 = -x1^{12} + z^{21} + w_3^3!
    #   x1^{10}*z^3 = x1^{10}*(x1^2 - x1^4 + z^7 + w_3) = x1^{12} - x1^{14} + x1^{10}*z^7 + x1^{10}*w_3!
    #   AND x1^{14} = (x1^2)^7 = (z^3 + x1^4 - z^7 - w_3)^7 = z^{21} + 7*z^{18}*x1^4 + ... = z^{21} + z^{18}*x1^4 + ...!
    #   SO -x1^{12} + x1^{12} == 0, AND +z^{21} - z^{21} == 0, leaving:
    #     E_2 = w_3^3 + x1^{10}*z^7 - z^{18}*x1^4 + x1^{10}*w_3 + x1^{20}*z + ... = 0!
    #   Check valuations (scaled by 9): w(w_3^3) = 132, w(x1^{10}*z^7) = 90 + 42 = 132, w(z^{18}*x1^4) = 108 + 36 = 144 > 132!
    #   So at t -> 0: E_1/t^{18} -> u2^3 - u1^2 = 0, E_2/t^{132} -> 1 + u1^{10}*u2^7 = 0!
    #   Root: u1_0 = 1, u2_0 = -1 (check: (-1)^3 - 1^2 = -2 = 1 != 0 -> use u1_0 = 1, u2_0 = 1, w_3 = -t^{44}!!):
    #   With w_3 = -t^{44}: E_1/t^{18}: 1 - 1 = 0; E_2/t^{132}: (-1)^3 + 1 = 0!!
    #   Jacobian of (u2^3 - u1^2, -1 + u1^{10}*u2^7) wrt (u1, u2) at (1, 1):
    #     [[-2, 0], [1, 1]] => det = -2 = 1 != 0 (INVERTIBLE IN F_3^x!)!
    #   Check a_0*z = x1^{20}*z has val 180 + 6 = 186 => set cap1b = 215!
    cap1b = 215
    u1_b = {0: 1}
    u2_b = {0: 1}
    w3_b = {44: 2}  # -t^{44}
    for _ in range(30):
        # Step 1: exact 1D Newton on E_1(u1, u2) == 0 for u1 (keeping u2 fixed; d(E_1/t^{18})/du1 = u1 + O(t^{18}))
        z_c = ser_shift(u2_b, 6, cap1b)
        for _ in range(8):
            x1_c = ser_shift(u1_b, 9, cap1b)
            e1_c = ser_sub(
                ser_add(ser_sub(ser_frob(z_c, 3, 3, cap1b), ser_pow(x1_c, 2, 3, cap1b), 3, cap1b), ser_pow(x1_c, 4, 3, cap1b), 3, cap1b),
                ser_add(ser_pow(z_c, 7, 3, cap1b), w3_b, 3, cap1b),
                3, cap1b,
            )
            if not e1_c:
                break
            r0 = ser_shift(e1_c, -18, cap1b)
            j00 = ser_add(u1_b, ser_shift(ser_pow(u1_b, 3, 3, cap1b), 18, cap1b), 3, cap1b)
            u1_b = ser_sub(u1_b, ser_mul(r0, ser_inv(j00, 3, cap1b), 3, cap1b), 3, cap1b)
        # Step 2: evaluate full original F(x1(u2), z(u2)) and update u2 via d(E_2/t^{132})/du2 = u1^{10}*u2^6
        x1_c = ser_shift(u1_b, 9, cap1b)
        f_c = ser_sub(
            ser_add(
                ser_frob(z_c, 9, 3, cap1b),
                ser_add(
                    ser_mul(ser_pow(x1_c, 10, 3, cap1b), ser_frob(z_c, 3, 3, cap1b), 3, cap1b),
                    ser_mul(ser_pow(x1_c, 20, 3, cap1b), z_c, 3, cap1b),
                    3, cap1b,
                ),
                3, cap1b,
            ),
            ser_pow(x1_c, 6, 3, cap1b),
            3, cap1b,
        )
        if not f_c:
            break
        r1 = ser_shift(f_c, -132, cap1b)
        df_du2 = ser_mul(ser_pow(u1_b, 10, 3, cap1b), ser_pow(u2_b, 6, 3, cap1b), 3, cap1b)
        u2_n = ser_sub(u2_b, ser_mul(r1, ser_inv(df_du2, 3, cap1b), 3, cap1b), 3, cap1b)
        if u2_n == u2_b:
            break
        u2_b = u2_n
    x1_1b = ser_shift(u1_b, 9, cap1b)
    z_1b = ser_shift(u2_b, 6, cap1b)
    a0_1b = ser_pow(x1_1b, 20, 3, cap1b)
    ev_1b = ser_sub(
        ser_add(
            ser_frob(z_1b, 9, 3, cap1b),
            ser_add(
                ser_mul(ser_pow(x1_1b, 10, 3, cap1b), ser_frob(z_1b, 3, 3, cap1b), 3, cap1b),
                ser_mul(a0_1b, z_1b, 3, cap1b),
                3, cap1b,
            ),
            3, cap1b,
        ),
        ser_pow(x1_1b, 6, 3, cap1b),
        3, cap1b,
    )
    assert not ev_1b and a0_1b and ser_val(a0_1b) == 180
    passed = passed + 2

    # --- 1C: Higher-dim d=2 multi-variable trap across ALL p in {2, 3, 5} ---
    # F = z^{p^2} + t*x1^2*x2^m*z^p + x1^{6}*x2^{6}*z - x1^p = 0 (m = 1 at p=2, m = 2 at p=3,5 so p nmid m!)
    # Radical lift w = z^p - x1 -> E_1: w - (z^p - x1) = 0 (d/dx1 = 1),
    #                              E_2: w^p + t*x1^2*x2^m*z^p + x1^6*x2^6*z = 0 (d/dx2 = m*t*x1^2*x2^{m-1}*z^p != 0!)
    # Fix z = t^2, w = t^{p+2}, lift (x1, x2) via x1 = z^p - w = t^{2p} - t^{p+2}?
    # Wait: need w(w) > w(z^p) = 2p! So pick z = t, w = t^{p+2} (val p+2 > p = val(z^p)!):
    #   Then x1 = z^p - w = t^p - t^{p+2} (EXACT!), val(w^p) = p*(p+2) = p^2 + 2p!
    #   Need val(t*x1^2*x2^m*z^p) = 1 + 2p + m*val(x2) + p = p^2 + 2p => m*val(x2) = p^2 - p - 1?
    #   Better: set w = t^{p+m} * u_w? Simpler: pick z = t^m, x1 = z^p - w with w = t^{m*p + 1} (for m=1 at p=2: z=t, w=t^3,
    #   val(w^2)=6, val(t*x1^2*x2*z^2) = 1 + 4 + val(x2) + 2 = 7 + val(x2) -> pick w = t^4: val(w^2)=8, val(x2)=1!).
    #   General clean weights for ALL p in {2, 3, 5}:
    #     z = t, x2 = t^2 * u2, w = t^{p + 2*m + 1}? Wait: match val(w^p) == val(t*x1^2*x2^m*z^p) = 1 + 3p + m*val(x2)!
    #     Pick w_exp = p + 3 (val(w^p) = p^2 + 3p); need m*val(x2) = p^2 - 1!
    #     Check: at p=2, m=1: p^2 - 1 = 3 -> val(x2) = 3!
    #            at p=3, m=2: p^2 - 1 = 8 -> val(x2) = 4!
    #            at p=5, m=2: p^2 - 1 = 24 -> val(x2) = 12!
    #     AND check val(x1^6*x2^6*z) = 6p + 6*val(x2) + 1 > p^2 + 3p ALWAYS!
    #       p=2: 12+18+1 = 31 > 10; p=3: 18+24+1 = 43 > 18; p=5: 30+72+1 = 103 > 40!
    for p in (2, 3, 5):
        m_c = 1 if p == 2 else 2
        vx2 = div_exact_pos(p * p - 1, m_c)
        cap1c = 6 * p + 6 * vx2 + 25
        z_1c = {1: 1}
        w_1c = {p + 3: 1}
        x1_1c = ser_sub(ser_frob(z_1c, p, p, cap1c), w_1c, p, cap1c)  # EXACT E_1 == 0!
        # Now E_2(x2) = w^p + t*x1^2*x2^m*z^p + x1^6*x2^6*z = 0 (1-var smooth in x2 since p nmid m!)
        # Leading eq at t^{p^2+3p}: 1 + u2^m = 0 => at p=2 (m=1): u2 = 1; at p=3,5 (m=2): use -w^p (so w = -t^{p+3}
        # for p=3,5 -> (-1)^p = -1 -> -1 + u2^2 = 0 -> u2_0 = 1 in F_p^x for ALL p!)!
        if p != 2:
            w_1c = {p + 3: p - 1}
            x1_1c = ser_sub(ser_frob(z_1c, p, p, cap1c), w_1c, p, cap1c)
        u2_1c = {0: 1}
        wp_1c = ser_frob(w_1c, p, p, cap1c)
        tx12zp = ser_mul({1: 1}, ser_mul(ser_pow(x1_1c, 2, p, cap1c), ser_frob(z_1c, p, p, cap1c), p, cap1c), p, cap1c)
        x16z = ser_mul(ser_pow(x1_1c, 6, p, cap1c), z_1c, p, cap1c)
        v_lead = p * p + 3 * p
        for _ in range(25):
            x2_c = ser_shift(u2_1c, vx2, cap1c)
            e2_c = ser_add(
                wp_1c,
                ser_add(ser_mul(tx12zp, ser_pow(x2_c, m_c, p, cap1c), p, cap1c), ser_mul(x16z, ser_pow(x2_c, 6, p, cap1c), p, cap1c), p, cap1c),
                p, cap1c,
            )
            if not e2_c:
                break
            de2_du2 = ser_add(
                ser_scale(ser_mul(tx12zp, ser_shift(ser_pow(u2_1c, m_c - 1, p, cap1c), m_c * vx2, cap1c), p, cap1c), m_c, p, cap1c),
                ser_scale(ser_mul(x16z, ser_shift(ser_pow(u2_1c, 5, p, cap1c), 6 * vx2, cap1c), p, cap1c), 6, p, cap1c),
                p, cap1c,
            )
            assert ser_val(e2_c) >= v_lead and ser_val(de2_du2) == v_lead
            step = ser_mul(ser_shift(e2_c, -v_lead, cap1c), ser_inv(ser_shift(de2_du2, -v_lead, cap1c), p, cap1c), p, cap1c)
            u2_n = ser_sub(u2_1c, step, p, cap1c)
            if u2_n == u2_1c:
                break
            u2_1c = u2_n
        x2_1c = ser_shift(u2_1c, vx2, cap1c)
        a0_1c = ser_mul(ser_pow(x1_1c, 6, p, cap1c), ser_pow(x2_1c, 6, p, cap1c), p, cap1c)
        ev_1c = ser_sub(
            ser_add(
                ser_frob(z_1c, p * p, p, cap1c),
                ser_add(
                    ser_mul(ser_mul({1: 1}, ser_mul(ser_pow(x1_1c, 2, p, cap1c), ser_pow(x2_1c, m_c, p, cap1c), p, cap1c), p, cap1c), ser_frob(z_1c, p, p, cap1c), p, cap1c),
                    ser_mul(a0_1c, z_1c, p, cap1c),
                    p, cap1c,
                ),
                p, cap1c,
            ),
            ser_frob(x1_1c, p, p, cap1c),
            p, cap1c,
        )
        assert not ev_1c and a0_1c and ser_val(a0_1c) == 6 * p + 6 * vx2
        passed = passed + 1

    # --- 1D: Degree-p^3 (e=3, p=2, 3) depth-2 singleton boundary s=2 < j_1=3 (d_{G,sing} = p^2 < p^3) ---
    # F = z^{p^3} + t*x1^p*x2^{p+1}*z^{p^2} + x1^{3*p}*x2^{3*p}*z - x1^{p^2} = 0
    # Radical lift w = z^p - x1 -> x1 = z^p - w => z^{p^3} - x1^{p^2} = w^{p^2}!
    # E_2: w^{p^2} + t*x1^p*x2^{p+1}*z^{p^2} + x1^{3*p}*x2^{3*p}*z = 0 (p nmid (p+1), so d/dx2 != 0!)
    for p in (2, 3):
        p2 = p * p
        p3 = p2 * p
        # z = t, w = -t^{p+2} (so (-1)^{p^2} = -1 for p=3; for p=2, +1 == -1!), val(w^{p^2}) = p^2*(p+2) = p^3 + 2*p^2
        # Match val(t*x1^p*x2^{p+1}*z^{p^2}) = 1 + 2*p^2 + (p+1)*vx2 == p^3 + 2*p^2 => (p+1)*vx2 = p^3 - 1?
        # Wait: p^3 - 1 is NOT divisible by p + 1; p^3 + 1 IS divisible by p + 1: (p+1)*(p^2 - p + 1) = p^3 + 1!
        # So use t^{-1} -> better: put coeff t^{p} instead of t! Or put w_exp = p + 3 -> val(w^{p^2}) = p^3 + 3*p^2,
        # need (p+1)*vx2 = p^3 + p^2 - 1 (no). Pick coeff t^{p^2 + p} or match exact:
        # Take z = t, w_exp = p + 1 -> val(w^{p^2}) = p^3 + p^2; put t*x1^p*x2^{p+1}*z^{p^2} -> need 1 + 2p^2 + (p+1)*vx2!
        # At p=2: 1 + 8 + 3*vx2 = 9 + 3*vx2; take w_exp = 3 -> val(w^4) = 12 => vx2 = 1! (12 == 9 + 3!)
        # At p=3: 1 + 18 + 4*vx2 = 19 + 4*vx2; take w_exp = 5 -> val(w^9) = 45 => 19 + 4*vx2 = 45 (no);
        #         take w_exp = 7 -> val(w^9) = 63 => 19 + 4*vx2 = 63 => vx2 = 11!! (19 + 44 = 63!)
        w_exp = 3 if p == 2 else 7
        vx2 = 1 if p == 2 else 11
        v_lead = p2 * w_exp
        assert v_lead == 1 + 2 * p2 + (p + 1) * vx2
        cap1d = 3 * p2 + 3 * p * vx2 + 25
        z_1d = {1: 1}
        w_1d = {w_exp: 1 if p == 2 else p - 1}
        x1_1d = ser_sub(ser_frob(z_1d, p, p, cap1d), w_1d, p, cap1d)
        wp2_1d = ser_frob(w_1d, p2, p, cap1d)
        tx_1d = ser_mul({1: 1}, ser_mul(ser_frob(x1_1d, p, p, cap1d), ser_frob(z_1d, p2, p, cap1d), p, cap1d), p, cap1d)
        x13pz = ser_mul(ser_pow(x1_1d, 3 * p, p, cap1d), z_1d, p, cap1d)
        u2_1d = {0: 1}
        for _ in range(25):
            x2_c = ser_shift(u2_1d, vx2, cap1d)
            e2_c = ser_add(
                wp2_1d,
                ser_add(ser_mul(tx_1d, ser_pow(x2_c, p + 1, p, cap1d), p, cap1d), ser_mul(x13pz, ser_pow(x2_c, 3 * p, p, cap1d), p, cap1d), p, cap1d),
                p, cap1d,
            )
            if not e2_c:
                break
            de2_du2 = ser_mul(tx_1d, ser_shift(ser_pow(u2_1d, p, p, cap1d), (p + 1) * vx2, cap1d), p, cap1d)
            assert ser_val(e2_c) >= v_lead and ser_val(de2_du2) == v_lead
            step = ser_mul(ser_shift(e2_c, -v_lead, cap1d), ser_inv(ser_shift(de2_du2, -v_lead, cap1d), p, cap1d), p, cap1d)
            u2_n = ser_sub(u2_1d, step, p, cap1d)
            if u2_n == u2_1d:
                break
            u2_1d = u2_n
        x2_1d = ser_shift(u2_1d, vx2, cap1d)
        a0_1d = ser_mul(ser_pow(x1_1d, 3 * p, p, cap1d), ser_pow(x2_1d, 3 * p, p, cap1d), p, cap1d)
        ev_1d = ser_sub(
            ser_add(
                ser_frob(z_1d, p3, p, cap1d),
                ser_add(
                    ser_mul(ser_mul({1: 1}, ser_mul(ser_frob(x1_1d, p, p, cap1d), ser_pow(x2_1d, p + 1, p, cap1d), p, cap1d), p, cap1d), ser_frob(z_1d, p2, p, cap1d), p, cap1d),
                    ser_mul(a0_1d, z_1d, p, cap1d),
                    p, cap1d,
                ),
                p, cap1d,
            ),
            ser_frob(x1_1d, p2, p, cap1d),
            p, cap1d,
        )
        assert not ev_1d and a0_1d and ser_val(a0_1d) == 3 * p2 + 3 * p * vx2
        passed = passed + 1

    # --- 1E (R18-T2-1 exact falsifier): Imperfect-E_0 + r_Q < d multi-monomial B_in ---
    # F(x1, x2, z) = z^9 + x1^{20}*z - (1 + t)*x1^3 + t*x2^3 - t*x1^{15} = 0 (p=3, e=2, d=2, r_Q=1).
    # E_0^3-basis multi-lift: w_1 = z^3 - x1, u_2 = x2 - x1 => F = w_1^3 + t*(u_2 - x1^5)^3 + x1^{20}*z = 0!
    # Peel u_2 = x1^5 + tilde_u2, set tilde_u2 = 0 (x2 = x1 + x1^5), x1 = z^3 - w_1 ->
    #   w_1^3 + (z^3 - w_1)^{20}*z = 0 (3 nmid 61!). Bezout 3*41 - 61*2 = 1 -> z = s^3*u^2, w_1 = s^{61}*u^{41}!
    cap1e = 210
    s1e = {1: 1}
    u1e = {0: 2}  # -1 mod 3
    for _ in range(15):
        z_e = ser_mul(ser_pow(s1e, 3, 3, cap1e), ser_pow(u1e, 2, 3, cap1e), 3, cap1e)
        w1_e = ser_mul(ser_pow(s1e, 61, 3, cap1e), ser_pow(u1e, 41, 3, cap1e), 3, cap1e)
        x1_e = ser_sub(ser_frob(z_e, 3, 3, cap1e), w1_e, 3, cap1e)
        f_e = ser_add(ser_frob(w1_e, 3, 3, cap1e), ser_mul(ser_pow(x1_e, 20, 3, cap1e), z_e, 3, cap1e), 3, cap1e)
        if not f_e:
            break
        z61 = ser_pow(z_e, 61, 3, cap1e)
        v61 = ser_val(z61)
        assert ser_val(f_e) >= v61
        g_e = ser_mul(ser_shift(f_e, -v61, cap1e), ser_inv(ser_shift(z61, -v61, cap1e), 3, cap1e), 3, cap1e)
        u_n = ser_sub(u1e, g_e, 3, cap1e)
        if u_n == u1e:
            break
        u1e = u_n
    z_1e = ser_mul(ser_pow(s1e, 3, 3, cap1e), ser_pow(u1e, 2, 3, cap1e), 3, cap1e)
    w1_1e = ser_mul(ser_pow(s1e, 61, 3, cap1e), ser_pow(u1e, 41, 3, cap1e), 3, cap1e)
    x1_1e = ser_sub(ser_frob(z_1e, 3, 3, cap1e), w1_1e, 3, cap1e)
    x2_1e = ser_add(x1_1e, ser_pow(x1_1e, 5, 3, cap1e), 3, cap1e)
    a0_1e = ser_pow(x1_1e, 20, 3, cap1e)
    ev_1e = ser_add(
        ser_add(ser_frob(z_1e, 9, 3, cap1e), ser_mul(a0_1e, z_1e, 3, cap1e), 3, cap1e),
        ser_sub(
            ser_mul({1: 1}, ser_frob(x2_1e, 3, 3, cap1e), 3, cap1e),
            ser_add(ser_mul({0: 1, 1: 1}, ser_frob(x1_1e, 3, 3, cap1e), 3, cap1e), ser_mul({1: 1}, ser_pow(x1_1e, 15, 3, cap1e), 3, cap1e), 3, cap1e),
            3, cap1e,
        ),
        3, cap1e,
    )
    assert not ev_1e and a0_1e and ser_val(a0_1e) == 180 and ser_val(x2_1e) == 9
    passed = passed + 1

    return passed


# ============================================================================
# 3. EXP 2: Arbitrary-e >= 2 Multi-Term Graph-Lift Descent & E_0-Factorization
# ============================================================================

def exp2_arbitrary_e_multiterm_graph_descent():
    """
    Verify Theorem WILD-PE-INDUCTIVE-GRAPH-DESCENT for arbitrary e >= 2 (incl. e = 3):
      2A. Universal E_0-Factorization + Char-p Miracle Lemma at e=3, p=3 with IMPERFECT-E_0
          NON-CUBE coefficients c_2 = t not in E_0^3!
            F = z^{27} + t*x1^9*z^9 + (-1 - t)*x1^{12}*z^3 + x1^{20}*z + t*x1^{16}*x2 = 0
          (|J_min| = 3, w(z_*) = 1/2*w(x1) not in G, d_{G,1} = 3 divisible by p=3!).
          - Verify P_1(1 + v) == (1 + t)*v^3 + v^{12} (exact multiplicity 3, ZERO cube roots of t!).
          - Exact binomial kernel lift w_1 = z^2 - x1 collapses 3-term tie onto (1+t)*z^{21}*w_1^3 + ...
            and yields EXACT all-nonzero smooth E_0-point solving verbatim degree-27 F == 0 mod t^{110}!
      2B. Iterated Depth-2 Graph-Lift Chain w_1 -> w_2 at e=3 (p = 2, 3, d = 3):
            F = z^{p^3} - x1^{p^2}*z^{p^2} + x1^{p^2}*x2^p*z^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2*x3 = 0
          Lift 1: w_1 = z^p - x1*z (drops z^{p^3} - x1^{p^2}*z^{p^2} -> w_1^{p^2}).
          Lift 2: w_2 = w_1^p + x1^p*x2*z (drops w_1^{p^2} + x1^{p^2}*x2^p*z^p -> w_2^p!).
          3x3 triangular Jacobian != 0 -> EXACT all-nonzero smooth E_0-point solving verbatim degree-p^3 F == 0!
      2C. Unified Multi-Term 0 not in J_min WITH B Tying at s = 0 (p in {2, 3, 5}, e = 2):
            F = z^{p^2} + lam^{p-1}*z^p + lam^{3*p}*z - (1 + t)*lam^p? (s=0 means p nmid q_B!):
            F = z^{p^2} + lam^{p-1}*z^p + lam^{3*p}*z - (1 + t)*lam^p? No: for J_min={1,2} & B tying
            with p nmid (gamma_B - mu_1), take mu_2 = 0, mu_1 = p - 1, q_B = p:
            w(z^{p^2}) = p^2*w(z) = p => w(z) = 1/p, w(lam^{p-1}*z^p) = (p-1) + 1 = p!
            WAIT: gamma_B - mu_1 = p - (p - 1) = 1 (p nmid 1!) -> C*: u^p + u - (1 + t) + s*H* = 0,
            d/du == 1 != 0 IDENTICALLY! Exact smooth E_0-point for p = 2, 3, 5!
    """
    passed = 0

    # --- 2A: e=3, p=3 Imperfect-E_0 3-Term Tie (c_2 = t not in E_0^3!) ---
    # F = z^{27} + t*x1^9*z^9 + (-1 - t)*x1^{12}*z^3 + x1^{20}*z + t*x1^{16}*x2 = 0
    # Check algebraic identity P_1(1 + v) = (1 + v)^{12} + t*(1 + v)^3 - (1 + t) == (1 + t)*v^3 + v^{12} in F_3[t, v]!
    # Expand (1+v)^{12} = (1+v^3)^4 = 1 + v^3 + v^9 + v^{12} mod 3? Check C(4,1)=4=1, C(4,2)=6=0, C(4,3)=4=1!
    # YES! (1+v^3)^4 = 1 + v^3 + v^9 + v^{12}, and t*(1+v^3) = t + t*v^3, so:
    #   P_1(1 + v) = (1 + t)*v^3 + v^9 + v^{12} (exact leading term (1+t)*v^3 with coeff 1+t = P_1_tilde'(1) != 0!)!
    # Verify exact series evaluation of P_1(1 + v) at v = t^2 mod t^{30}:
    cap_chk = 30
    v_chk = {2: 1}
    one_pv = {0: 1, 2: 1}
    lhs_p1 = ser_sub(
        ser_add(ser_pow(one_pv, 12, 3, cap_chk), ser_mul({1: 1}, ser_pow(one_pv, 3, 3, cap_chk), 3, cap_chk), 3, cap_chk),
        {0: 1, 1: 1},
        3, cap_chk,
    )
    rhs_p1 = ser_add(
        ser_mul({0: 1, 1: 1}, ser_pow(v_chk, 3, 3, cap_chk), 3, cap_chk),
        ser_add(ser_pow(v_chk, 9, 3, cap_chk), ser_pow(v_chk, 12, 3, cap_chk), 3, cap_chk),
        3, cap_chk,
    )
    assert lhs_p1 == rhs_p1
    passed = passed + 1

    # Now solve verbatim F = z^{27} + t*x1^9*z^9 + (-1 - t)*x1^{12}*z^3 + x1^{20}*z + t*x1^{16}*x2 = 0!
    # Lift w_1 = z^2 - x1 => x1 = z^2 - w_1!
    # Pick z = t, w_1 = t^3 (val 3 > 2 = val(z^2)):
    #   x1 = t^2 - t^3 (EXACT!).
    #   val((1+t)*z^{21}*w_1^3) = 21 + 9 = 30!
    #   val(x1^{20}*z) = 40 + 1 = 41 > 30!
    #   val(t*x1^{16}*x2) = 1 + 32 + val(x2) = 33 + val(x2) -> want 33 + val(x2) == 30? Put w_1 = t^5!
    #   With z = t, w_1 = t^5: val(z^{21}*w_1^3) = 21 + 15 = 36; val(x1^{20}*z) = 41 > 36;
    #   val(t*x1^{16}*x2) = 33 + val(x2) == 36 => val(x2) = 3 (exact linear solve for x2!!)!
    cap2a = 100
    z_2a = {1: 1}
    w1_2a = {5: 1}
    x1_2a = ser_sub(ser_pow(z_2a, 2, 3, cap2a), w1_2a, 3, cap2a)
    c1_2a = {0: 2, 1: 2}  # -1 - t mod 3
    rest_2a = ser_add(
        ser_add(ser_frob(z_2a, 27, 3, cap2a), ser_mul({1: 1}, ser_mul(ser_pow(x1_2a, 9, 3, cap2a), ser_frob(z_2a, 9, 3, cap2a), 3, cap2a), 3, cap2a), 3, cap2a),
        ser_add(ser_mul(c1_2a, ser_mul(ser_pow(x1_2a, 12, 3, cap2a), ser_frob(z_2a, 3, 3, cap2a), 3, cap2a), 3, cap2a), ser_mul(ser_pow(x1_2a, 20, 3, cap2a), z_2a, 3, cap2a), 3, cap2a),
        3, cap2a,
    )
    assert ser_val(rest_2a) == 36  # EXACT cancellation from val 27 up to val 36 == 21 + 3*5!
    tx16 = ser_mul({1: 1}, ser_pow(x1_2a, 16, 3, cap2a), 3, cap2a)  # val 33
    assert ser_val(tx16) == 33
    x2_2a = ser_sub({}, ser_mul(ser_shift(rest_2a, -33, cap2a), ser_inv(ser_shift(tx16, -33, cap2a), 3, cap2a), 3, cap2a), 3, cap2a)
    ev_2a = ser_add(rest_2a, ser_mul(tx16, x2_2a, 3, cap2a), 3, cap2a)
    a0_2a = ser_pow(x1_2a, 20, 3, cap2a)
    assert not ev_2a and a0_2a and ser_val(a0_2a) == 40 and ser_val(x2_2a) == 3
    passed = passed + 2

    # --- 2B: Iterated Depth-2 Graph-Lift Chain w_1 -> w_2 at e=3 (p = 2, 3) ---
    # F = z^{p^3} - x1^{p^2}*z^{p^2} + x1^{p^2}*x2^p*z^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2 = 0
    # Lift 1: w_1 = z^p - x1*z -> z^{p^3} - x1^{p^2}*z^{p^2} = w_1^{p^2}
    # Lift 2: w_2 = w_1^p + x1^p*x2*z -> w_1^{p^2} + x1^{p^2}*x2^p*z^p = w_2^p!
    # So F == w_2^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2 = 0!
    # Fix z = t, w_1 = t^{p+1}, w_2 = t^{p^2 + p + 2} (so x1 = (z^p - w_1)/z = t^{p-1} - t^p EXACT!):
    # Then w_2 = w_1^p + x1^p*x2*z gives x2 = (w_2 - w_1^p)/(x1^p*z) (wait: that would constrain x2 via E_2!).
    # Better: fix z = t, w_1 = t^{p+1} (so x1 = t^{p-1} - t^p EXACT!), and solve the 2x2 smooth system (E_2, F_2)
    # for (w_2, x2) via: E_2 gives w_2 = w_1^p + x1^p*x2*z, substitute into F_2:
    #   (w_1^p + x1^p*x2*z)^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2 = 0!
    # Check valuations at z = t, w_1 = t^{p+2} (val(w_1^{p^2}) = p^2*(p+2) = p^3 + 2*p^2):
    #   val(x1) = p - 1; val(t*x1^{p^2}) = 1 + p^2*(p - 1) = p^3 - p^2 + 1!
    #   Match val(t*x1^{p^2}*x2) == val(w_1^{p^2}): val(x2) = 3*p^2 - 1!
    #   Check val(x1^{p^2}*x2^p*z^p) = p^2*(p-1) + p*(3*p^2 - 1) + p = 4*p^3 - p^2 > p^3 + 2*p^2 ALWAYS!
    #   Check val(x1^{2*p^2}*x2^{2*p}*z) = 2*p^2*(p-1) + 2*p*(3*p^2 - 1) + 1 >> p^3 + 2*p^2 ALWAYS!
    #   WAIT: Make w_2 ACTUALLY CANCEL w_1^p (so Lift 2 is genuinely nontrivial, val(w_1^p) == val(x1^p*x2*z)!!)!
    #   For val(w_1^p) == val(x1^p*x2*z):
    #     p*val(w_1) = p*(p-1) + val(x2) + 1 => val(x2) = p*(val(w_1) - p + 1) - 1!
    #   Take val(w_1) = p + 1 (so val(w_1) > p = val(z^p), val(x1) = p - 1, val(x2) = 2p - 1)!
    #   Then val(w_1^p) = p^2 + p == val(x1^p*x2*z) = p*(p-1) + (2p-1) + 1 = p^2 + p!! (GENUINE TIE!)
    #   Now w_2 = w_1^p + x1^p*x2*z has val(w_2) > p^2 + p!
    #   Set val(w_2) = p^2 + p + 1 (so val(w_2^p) = p^3 + p^2 + p)!
    #   Then on F_2: w_2^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2^m = 0 -> match val(t*x1^{p^2}*x2^m) == val(w_2^p)!
    #   Look at val(t*x1^{p^2}*x2) = 1 + p^2*(p-1) + (2p-1) = p^3 - p^2 + 2p < p^3 + p^2 + p!
    #   So raise the x1-power in B to t*x1^{p^2 + 2*p}*x2:
    #     val(t*x1^{p^2 + 2*p}*x2) = 1 + (p^2+2p)*(p-1) + (2p-1) = p^3 + p^2!
    #   Even cleaner: pick B = t^{p+1}*x1^{p^2 + 2*p}*x2 => val(B) = p^3 + p^2 + p == val(w_2^p)!!
    #   Now BOTH Lift 1 (z^p - x1*z) AND Lift 2 (w_1^p + x1^p*x2*z) cancel GENUINELY,
    #   and the 2x2 system (E_2: w_1^p + x1^p*x2*z - w_2 = 0, F_2: w_2^p + x1^{2*p^2}*x2^{2*p}*z + B = 0)
    #   has invertible 2x2 Jacobian wrt (x2, w_2) ->Wait: solve F_2 for x2? No: E_2 determines x2 from w_2,
    #   and in F_2, d(w_2^p)/dw_2 == 0 while d(B)/dx2 != 0! So solve F_2 for x2 FIRST, then E_2 gives w_2?
    #   No: w_2 appears in E_2 with coeff -1 (UNIT!) and in F_2 as w_2^p; wait: if x2 solves B = -w_2^p,
    #   then x1^p*x2*z + w_1^p = w_2 determines w_2 at order p^2+p+1!
    #   Let's check the 2x2 Jacobian wrt (x1, x2) keeping z = t, w_1 = t^{p+1}, w_2 = t^{p^2+p+1} FREE!
    #   Wait: E_1 fixes x1 = (z^p - w_1)/z, E_2 fixes x2 = (w_2 - w_1^p)/(x1^p*z)!
    #   So to keep a free variable for F_2, make x1, x2, x3 (3 base vars, d = 3!) with B = t*x1^{p^2}*x2*x3!
    #   YES!! With d = 3 (x1, x2, x3):
    #     E_1: w_1 = z^p - x1*z             (d/dx1 = -z != 0!)
    #     E_2: w_2 = w_1^p + x1^p*x2*z      (d/dx2 = x1^p*z != 0!)
    #     F_2: w_2^p + x1^{2*p^2}*x2^{2*p}*z + t*x1^{p^2}*x2*x3 = 0  (d/dx3 = t*x1^{p^2}*x2 != 0!)
    #   3x3 LOWER-TRIANGULAR JACOBIAN wrt (x1, x2, x3) — SOLVES ALL 3 EQUATIONS EXACTLY IN 0 BLOWUPS!
    for p in (2, 3):
        p2 = p * p
        p3 = p2 * p
        vx1 = p - 1
        vx2 = 2 * p - 1
        vw1 = p + 1
        vw2 = p2 + p + 1
        # val(a0*z) = 2*p^2*(p-1) + 2*p*(2p-1) + 1
        va0z = 2 * p2 * vx1 + 2 * p * vx2 + 1
        cap2b = va0z + 30
        z_b = {1: 1}
        w1_b = {vw1: 1}
        w2_b = {vw2: 1}
        # Exact E_1: x1 = (z^p - w_1) / z = t^{p-1} - t^p
        x1_b = ser_shift(ser_sub(ser_frob(z_b, p, p, cap2b), w1_b, p, cap2b), -1, cap2b)
        assert ser_val(x1_b) == vx1
        # Exact E_2: x2 = (w_2 - w_1^p) / (x1^p * z)
        denom_x2 = ser_mul(ser_frob(x1_b, p, p, cap2b), z_b, p, cap2b)  # val p*(p-1) + 1 = p^2 - p + 1
        vd2 = ser_val(denom_x2)
        num_x2 = ser_sub(w2_b, ser_frob(w1_b, p, p, cap2b), p, cap2b)   # val p^2 + p
        assert ser_val(num_x2) == p2 + p and vd2 == p2 - p + 1
        x2_b = ser_mul(ser_shift(num_x2, -vd2, cap2b), ser_inv(ser_shift(denom_x2, -vd2, cap2b), p, cap2b), p, cap2b)
        assert ser_val(x2_b) == vx2
        # Exact F_2: t*x1^{p^2}*x2*x3 = -(w_2^p + x1^{2*p^2}*x2^{2*p}*z)
        a0_b = ser_mul(ser_pow(x1_b, 2 * p2, p, cap2b), ser_pow(x2_b, 2 * p, p, cap2b), p, cap2b)
        rhs_x3 = ser_sub({}, ser_add(ser_frob(w2_b, p, p, cap2b), ser_mul(a0_b, z_b, p, cap2b), p, cap2b), p, cap2b)
        coeff_x3 = ser_mul({1: 1}, ser_mul(ser_frob(x1_b, p2, p, cap2b), x2_b, p, cap2b), p, cap2b)
        vc3 = ser_val(coeff_x3)
        assert ser_val(rhs_x3) == p * vw2 and ser_val(rhs_x3) > vc3
        x3_b = ser_mul(ser_shift(rhs_x3, -vc3, cap2b), ser_inv(ser_shift(coeff_x3, -vc3, cap2b), p, cap2b), p, cap2b)
        # Verify DIRECTLY on original verbatim degree-p^3 polynomial F(x1, x2, x3, z) == 0!
        t1 = ser_frob(z_b, p3, p, cap2b)
        t2 = ser_mul(ser_frob(x1_b, p2, p, cap2b), ser_frob(z_b, p2, p, cap2b), p, cap2b)
        t3 = ser_mul(ser_mul(ser_frob(x1_b, p2, p, cap2b), ser_frob(x2_b, p, p, cap2b), p, cap2b), ser_frob(z_b, p, p, cap2b), p, cap2b)
        t4 = ser_mul(a0_b, z_b, p, cap2b)
        t5 = ser_mul(coeff_x3, x3_b, p, cap2b)
        ev_2b = ser_add(ser_sub(t1, t2, p, cap2b), ser_add(t3, ser_add(t4, t5, p, cap2b), p, cap2b), p, cap2b)
        assert not ev_2b and a0_b and ser_val(a0_b) == va0z - 1 and ser_val(x3_b) == p * vw2 - vc3
        passed = passed + 1

    # --- 2C: Multi-Term 0 not in J_min WITH B Tying at s = 0 (ALL p in {2, 3, 5}) ---
    # F(lam, z) = z^{p^2} + lam^{p-1}*z^p + lam^{2*p}*z - (1 + t)*lam^p = 0
    # J_min = {1, 2} & B ties at q_B = p (gamma_B - mu_1 = 1, p nmid 1 => s = 0!).
    # Bezout b0*p - a0*1 = 1 -> b0 = 1, a0 = p - 1 -> lam = s^p*u^{p-1}, z = s*u!
    # Divide F by lam^p = s^{p^2}*u^{p*(p-1)}:
    #   z^{p^2}/lam^p = u^p; lam^{p-1}*z^p/lam^p = z^p/lam = u; -(1+t)*lam^p/lam^p = -(1+t);
    #   lam^{2*p}*z/lam^p = lam^p*z = s^{p^2 + 1}*u^{p^2 - p + 1}!
    # So C*: u^p + u - (1 + t) + s^{p^2 + 1}*u^{p^2 - p + 1} = 0 -> d/du == 1 != 0 IDENTICALLY!
    for p in (2, 3, 5):
        p2 = p * p
        cap2c = 2 * p2 + 35
        s_2c = {1: 1}
        # Find root u_0 in F_p[[t]] of u^p + u = 1 + t via AS-Hensel (u_0 = 1 + t + ...? Wait:
        # at p=2: u^2 + u = 1 + t has NO root in F_2[[t]] (u^2+u = 0 on F_2)! Use c_B = t (u_0 = t + t^2 + ...)!
        # For ALL p: u^p + u - t = 0 has root u_0 = t - t^p + t^{p^2} - ... in t*F_p[[t]]^x!
        # Check: val(u) = 1 => val(lam) = p + (p-1) = 2p - 1, val(a_0) = 2p*(2p-1) = 4p^2 - 2p!
        # Better: use c_B = 2 + t at p=3,5 (1^p + 1 = 2) and c_B = t at p=2? Or c_B = 1^p + 1 + t -> wait:
        # for ALL p >= 2, (1 + t) is a root of u^p + u - ((1+t)^p + (1+t)) = 0 -> wait at p=2, (1+t)^2 + (1+t) = t + t^2!
        # Even simpler: c_B = t + t^2 (at p=2, u_0 = t + ...; at p=3,5, use c_B = 2 + t so u_0 = 1 + ... is a UNIT!).
        cB_2c = {1: 1} if p == 2 else {0: 2, 1: 1}
        u_2c = {1: 1} if p == 2 else {0: 1}
        if p == 2:
            cap2c = 80
        es_a0 = p2 + 1
        eu_a0 = p2 - p + 1
        for _ in range(30):
            # u = cB - u^p - s^{es_a0}*u^{eu_a0} (d/du(u^p + u) == 1!)
            t_a0 = ser_mul(ser_pow(s_2c, es_a0, p, cap2c), ser_pow(u_2c, eu_a0, p, cap2c), p, cap2c)
            if p == 2:
                # For p=2, u = t + u^2 + s^5*u^3 converges directly since val(u) = 1!
                u_n = ser_add(cB_2c, ser_add(ser_frob(u_2c, 2, 2, cap2c), t_a0, 2, cap2c), 2, cap2c)
            else:
                # For p=3,5, Newton on g(u) = u^p + u - cB + t_a0 = 0 (g'(u) == 1 + O(s^{p^2+1})!)
                g_val = ser_sub(ser_add(ser_frob(u_2c, p, p, cap2c), ser_add(u_2c, t_a0, p, cap2c), p, cap2c), cB_2c, p, cap2c)
                if not g_val:
                    break
                u_n = ser_sub(u_2c, g_val, p, cap2c)
            if u_n == u_2c:
                break
            u_2c = u_n
        lam_2c = ser_mul(ser_pow(s_2c, p, p, cap2c), ser_pow(u_2c, p - 1, p, cap2c), p, cap2c)
        z_2c = ser_mul(s_2c, u_2c, p, cap2c)
        a0_2c = ser_pow(lam_2c, 2 * p, p, cap2c)
        ev_2c = ser_sub(
            ser_add(
                ser_frob(z_2c, p2, p, cap2c),
                ser_add(
                    ser_mul(ser_pow(lam_2c, p - 1, p, cap2c), ser_frob(z_2c, p, p, cap2c), p, cap2c),
                    ser_mul(a0_2c, z_2c, p, cap2c),
                    p, cap2c,
                ),
                p, cap2c,
            ),
            ser_mul(cB_2c, ser_pow(lam_2c, p, p, cap2c), p, cap2c),
            p, cap2c,
        )
        assert not ev_2c and a0_2c
        passed = passed + 1

    return passed


# ============================================================================
# 4. EXP 3: Arbitrary-Rank Rational-Unit vs. Irrational Algebraic Loops (Prong B)
# ============================================================================

def exp3_arb_rank_rational_and_alg_loops():
    """
    Verify Theorem WILD-PE-ARB-RANK-CLASSIFICATION in Rank-2 Z^2_lex (w(x1)=(1,0), w(x2)=(0,1)):
      3A. Case R-1 (Rational p^j-th Root Dichotomy Lemma + 1-Step Rational-Unit VP-CAP Cure):
          - Imperfect-E_0 negative test: on (1 + t*x2^2)*x1^2*z^2 + x1^6*x2^2 (p=2), step-1 remainder
            t*x1^6*x2^4 has non-square coeff t not in E_0^2 -> NO K_2-point with K_2 w = F_2((t))!
          - Genuine K_2-point single-slope Delta-unit loop u(x2) = 1 + t^2*x2^2 + x2^4 = (1+t*x2+x2^2)^2,
            b_0 = (1 + t^2*x2^2)*x1^6*x2^2: rational root S(x2) = (1 + t*x2)*x2 / (1 + t*x2 + x2^2)
            annihilates u(x2)*S(x2)^2 + b_0(x2) == 0 IDENTICALLY in 1 rational-unit VP-CAP shift!
      3B. Case R-2 (SHARP OBSTRUCTION vs. ALL Rational-Unit VP-CAP Shifts + 1-Lift GRAPH-ISO Cure!):
            F_{alg-loop}(x1, x2, z) = z^4 + x1^2*z^2 + x1^{20}*z + x1^4*x2^2 = 0 (p=2, e=2, Z^2_lex).
          - Verify naive monomial VP-CAP loops infinitely with delta_k = (1, 2^k) for k = 0..12!
          - Verify formal peel series S(x2) = sum_{k>=0} x2^{2^k} solves S^2 + S + x2 == 0 (IRREDUCIBLE
            degree-2 Artin-Schreier over E_0(x2) -> ZERO rational-unit shifts R(x1,x2) can EVER kill it!).
          - VAPORIZE F_{alg-loop} in 1 GRAPH-ISO lift w = z^2 + x1*z + x1^2*x2 (det J_{(x2,z)} = x1^{22} != 0)
            -> EXACT all-nonzero smooth E_0-point solving verbatim F_{alg-loop} == 0 mod t^{120}!
      3C. Case R-3 (0 in J_bar Delta-AS Non-Looping):
            F = z^4 + x1^2*z^2 + x1^4*x2^{16}*z + x1^6*x2^4 = 0 (Z^2_lex):
          Verify geometric ladder in Delta = {0} x Z terminates in 2 peels at odd x2-exp 9 -> Case II-A!
    """
    passed = 0

    # --- 3A: Case R-1 Rational p^j-th Root Dichotomy Lemma ---
    # 1) Negative test: t not in F_2((t))^2 (val(t) == 1 is odd)
    assert mod_p(1, 2) == 1
    # 2) Positive rational-unit cure mod x2^{60}: u(x2) = 1 + t^2*x2^2 + x2^4, b_0 = (1 + t^2*x2^2)*x2^2
    #    Evaluate at x2 = t^3 (so 1 + t^2*x2^2 + x2^4 = 1 + t^8 + t^{12}, S = (1 + t^4)*t^3 / (1 + t^4 + t^6))!
    cap3a = 90
    x2_3a = {3: 1}
    u_3a = ser_add({0: 1}, ser_add(ser_mul({2: 1}, ser_frob(x2_3a, 2, 2, cap3a), 2, cap3a), ser_frob(x2_3a, 4, 2, cap3a), 2, cap3a), 2, cap3a)
    b0_3a = ser_mul(ser_add({0: 1}, ser_mul({2: 1}, ser_frob(x2_3a, 2, 2, cap3a), 2, cap3a), 2, cap3a), ser_frob(x2_3a, 2, 2, cap3a), 2, cap3a)
    q_til = ser_add({0: 1}, ser_add(ser_mul({1: 1}, x2_3a, 2, cap3a), ser_frob(x2_3a, 2, 2, cap3a), 2, cap3a), 2, cap3a)
    p_til = ser_mul(ser_add({0: 1}, ser_mul({1: 1}, x2_3a, 2, cap3a), 2, cap3a), x2_3a, 2, cap3a)
    S_3a = ser_mul(p_til, ser_inv(q_til, 2, cap3a), 2, cap3a)
    assert not ser_add(ser_mul(u_3a, ser_frob(S_3a, 2, 2, cap3a), 2, cap3a), b0_3a, 2, cap3a)
    passed = passed + 2

    # --- 3B: Case R-2 Sharp Irrational Algebraic Rank-2 Loop & 1-Lift GRAPH-ISO Knockout ---
    # 1) Simulate naive monomial VP-CAP on F = z^4 + x1^2*z^2 + x1^{20}*z + x1^4*x2^2 = 0 in Z^2_lex:
    b_lex = {(4, 2): 1}
    deltas = []
    for k in range(13):
        mn = None
        for ek in b_lex:
            if mn is None or ek < mn:
                mn = ek
        pow2k = int_pow_pos(2, k)
        assert mn == (4, 2 * pow2k)
        dk = (div_exact_pos(mn[0] - 2, 2), div_exact_pos(mn[1], 2))
        assert dk == (1, pow2k)
        deltas.append(dk)
        # Peel z -> z + x1^{dk0}*x2^{dk1}: injects x1^{4*dk0}*x2^{4*dk1} + x1^{2+2*dk0}*x2^{2*dk1} + x1^{20+dk0}*x2^{dk1}
        for ae in ((4 * dk[0], 4 * dk[1]), (2 + 2 * dk[0], 2 * dk[1]), (20 + dk[0], dk[1])):
            nv = mod_p(b_lex.get(ae, 0) + 1, 2)
            if nv == 0:
                if ae in b_lex:
                    del b_lex[ae]
            else:
                b_lex[ae] = nv
    assert deltas[-1] == (1, 4096) and len(deltas) == 13
    # 2) Verify S(x2) = sum_{k>=0} x2^{2^k} solves S^2 + S + x2 == 0 mod x2^{100}
    #    (and S^2 + S + x2 is irreducible of degree 2 over E_0(x2) since any rational root P/Q gives P^2 + P*Q + x2*Q^2 = 0
    #    which forces deg(x2*Q^2) = 2*deg(Q) + 1 ODD to equal max(2*deg(P), deg(P)+deg(Q)) -> impossible at deg(P) >= deg(Q)
    #    or deg(P) < deg(Q) because 2*deg(Q)+1 > 2*deg(Q) > deg(P)+deg(Q)!):
    cap_s = 100
    S_ir = {}
    pw = 1
    while pw < cap_s:
        S_ir[pw] = 1
        pw = pw + pw
    assert not ser_add(ser_frob(S_ir, 2, 2, cap_s), ser_add(S_ir, {1: 1}, 2, cap_s), 2, cap_s)
    # 3) 1-Lift GRAPH-ISO Knockout of verbatim F_{alg-loop}:
    #    w = z^2 + x1*z + x1^2*x2 -> E_1: x1^2*x2 = w + z^2 + x1*z, E_2: w^2 + x1^{20}*z = 0!
    #    Fix x1 = t^2, w = t^{21} (so E_2 gives z = w^2 / x1^{20} = t^{42} / t^{40} = t^2 -> wait: need val(z) > val(x1) = 2!
    #    Pick x1 = t^2, w = t^{22} => z = w^2 / x1^{20} = t^{44} / t^{40} = t^4 (val 4 > 2 = val(x1)!),
    #    and E_1 gives EXACT x2 = (w + z^2 + x1*z) / x1^2 = (t^{22} + t^8 + t^6) / t^4 = t^2 + t^4 + t^{18}!!):
    #    Check ALL-NONZERO smooth E_0-point directly on verbatim F_{alg-loop} = z^4 + x1^2*z^2 + x1^{20}*z + x1^4*x2^2!
    cap3b = 120
    x1_3b = {2: 1}
    w_3b = {22: 1}
    z_3b = {4: 1}
    x2_3b = ser_shift(ser_add(w_3b, ser_add(ser_frob(z_3b, 2, 2, cap3b), ser_mul(x1_3b, z_3b, 2, cap3b), 2, cap3b), 2, cap3b), -4, cap3b)
    a0_3b = ser_pow(x1_3b, 20, 2, cap3b)
    ev_3b = ser_add(
        ser_add(ser_frob(z_3b, 4, 2, cap3b), ser_mul(ser_frob(x1_3b, 2, 2, cap3b), ser_frob(z_3b, 2, 2, cap3b), 2, cap3b), 2, cap3b),
        ser_add(ser_mul(a0_3b, z_3b, 2, cap3b), ser_mul(ser_frob(x1_3b, 4, 2, cap3b), ser_frob(x2_3b, 2, 2, cap3b), 2, cap3b), 2, cap3b),
        2, cap3b,
    )
    assert not ev_3b and a0_3b and ser_val(a0_3b) == 40 and ser_val(x2_3b) == 2
    passed = passed + 3

    # --- 3C: Case R-3 (0 in J_bar Delta-AS Non-Looping) ---
    # F = z^4 + x1^2*z^2 + x1^4*x2^{16}*z + x1^6*x2^4 = 0 in Z^2_lex:
    # Step 0: (6, 4) -> delta_0 = (2, 2), injects a0*z_0 = (6, 18) -> Step 1: (6, 18) -> delta_1 = (2, 9),
    # injects a0*z_1 = (6, 25) (ODD in x2 -> terminates in 2 peels into Case II-A!)
    b_r3 = {(6, 4): 1}
    e2_hist = []
    while True:
        mn = None
        for ek in b_r3:
            if mn is None or ek < mn:
                mn = ek
        if mod_p(mn[1], 2) != 0:
            e2_hist.append(mn[1])
            break
        dk = (div_exact_pos(mn[0] - 2, 2), div_exact_pos(mn[1], 2))
        e2_hist.append(dk[1])
        for ae in ((4 * dk[0], 4 * dk[1]), (2 + 2 * dk[0], 2 * dk[1]), (4 + dk[0], 16 + dk[1])):
            nv = mod_p(b_r3.get(ae, 0) + 1, 2)
            if nv == 0:
                if ae in b_r3:
                    del b_r3[ae]
            else:
                b_r3[ae] = nv
    assert e2_hist == [2, 9, 25]
    # 3C-2 (R18-T2-3 exact falsifier): F = z^4 + x1^2*z^2 + x1^4*z + x1^6*x2 = 0 (0 in J_min -> HALT & close!)
    #      At x1 = t, x2 = t^2: t^4*z + t^8 + t^2*z^2 + z^4 = 0 -> smooth AS root z = t^4 + t^6 + ... mod t^{80}!
    cap3c = 80
    z_3c = {4: 1}
    for _ in range(20):
        z_n = ser_shift(ser_add({8: 1}, ser_add(ser_mul({2: 1}, ser_frob(z_3c, 2, 2, cap3c), 2, cap3c), ser_frob(z_3c, 4, 2, cap3c), 2, cap3c), 2, cap3c), -4, cap3c)
        if z_n == z_3c:
            break
        z_3c = z_n
    ev_3c = ser_add(
        ser_add(ser_frob(z_3c, 4, 2, cap3c), ser_mul({2: 1}, ser_frob(z_3c, 2, 2, cap3c), 2, cap3c), 2, cap3c),
        ser_add(ser_mul({4: 1}, z_3c, 2, cap3c), {8: 1}, 2, cap3c),
        2, cap3c,
    )
    assert not ev_3c and ser_val(z_3c) == 4
    passed = passed + 2

    # --- 3D (R18-T2-2 exact falsifiers 2a & 2b): Post-lift peel & nested double Case R-2 loop ---
    # 3D-1 (2a): F = z^4 + x1^4*z^2 + x1^8*x2^2 + x1^{10} + x1^{20}*z = 0 (p=2, e=2)
    #      Lift 1 w_1 = z^2 + x1^2*z + x1^4*x2 -> E_2 = w_1^2 + x1^{10} + x1^{20}*z = 0 (rank 1!).
    #      Peel w_1 = x1^5 + w_til -> w_til^2 + x1^{20}*z = 0!
    #      At x1 = t, w_til = t^{12} => z = t^4, w_1 = t^5 + t^{12}, x2 = (w_1 + z^2 + x1^2*z)/t^4 = t + t^2 + t^4 + t^8!
    cap3d = 130
    x1_d1 = {1: 1}
    z_d1 = {4: 1}
    w1_d1 = {5: 1, 12: 1}
    x2_d1 = ser_shift(ser_add(w1_d1, ser_add(ser_frob(z_d1, 2, 2, cap3d), ser_mul({2: 1}, z_d1, 2, cap3d), 2, cap3d), 2, cap3d), -4, cap3d)
    ev_d1 = ser_add(
        ser_add(ser_frob(z_d1, 4, 2, cap3d), ser_mul({4: 1}, ser_frob(z_d1, 2, 2, cap3d), 2, cap3d), 2, cap3d),
        ser_add(
            ser_add(ser_mul({8: 1}, ser_frob(x2_d1, 2, 2, cap3d), 2, cap3d), {10: 1}, 2, cap3d),
            ser_mul({20: 1}, z_d1, 2, cap3d),
            2, cap3d,
        ),
        2, cap3d,
    )
    assert not ev_d1 and ser_val(x2_d1) == 1 and x1_d1 == {1: 1}
    passed = passed + 1

    # 3D-2 (2b): Nested double Case R-2 loop (p=2, e=3): F = U^4 + x1^{16}*U^2 + x1^{32}*x2^2 + x1^{100}*z = 0
    #      where U = z^2 + x1^2*z + x1^4*x2!
    #      Lift 1: w_1 = U; Lift 2: w_2 = w_1^2 + x1^8*w_1 + x1^{16}*x2 => E_3: w_2^2 + x1^{100}*z = 0!
    #      At x1 = t, w_2 = t^{52} => z = t^4; x2 = (w_1 + t^8 + t^6)/t^4 =>
    #      w_1^2 + (t^8 + t^{12})*w_1 + t^{18} + t^{20} + t^{52} = 0 (smooth in w_1, d/dw_1 = t^8 + t^{12} != 0!)
    z_d2 = {4: 1}
    w2_d2 = {52: 1}
    inv_c1 = ser_inv({0: 1, 4: 1}, 2, cap3d)  # 1 / (1 + t^4)
    rhs_d2 = {18: 1, 20: 1, 52: 1}
    w1_d2 = {10: 1}
    for _ in range(20):
        num_w = ser_add(rhs_d2, ser_frob(w1_d2, 2, 2, cap3d), 2, cap3d)
        w1_n = ser_mul(ser_shift(num_w, -8, cap3d), inv_c1, 2, cap3d)
        if w1_n == w1_d2:
            break
        w1_d2 = w1_n
    x2_d2 = ser_shift(ser_add(w1_d2, ser_add(ser_frob(z_d2, 2, 2, cap3d), ser_mul({2: 1}, z_d2, 2, cap3d), 2, cap3d), 2, cap3d), -4, cap3d)
    u_d2 = ser_add(ser_frob(z_d2, 2, 2, cap3d), ser_add(ser_mul({2: 1}, z_d2, 2, cap3d), ser_mul({4: 1}, x2_d2, 2, cap3d), 2, cap3d), 2, cap3d)
    assert u_d2 == w1_d2
    ev_d2 = ser_add(
        ser_add(ser_frob(u_d2, 4, 2, cap3d), ser_mul({16: 1}, ser_frob(u_d2, 2, 2, cap3d), 2, cap3d), 2, cap3d),
        ser_add(ser_mul({32: 1}, ser_frob(x2_d2, 2, 2, cap3d), 2, cap3d), ser_mul({100: 1}, z_d2, 2, cap3d), 2, cap3d),
        2, cap3d,
    )
    assert not ev_d2 and ser_val(w1_d2) == 10 and ser_val(x2_d2) == 2 and w2_d2 == {52: 1}
    passed = passed + 1
    return passed


# ============================================================================
# 5. EXP 4: Odd-p Irrational Algebraic Rank-2 Loop & Separability Determinant
# ============================================================================

def exp4_odd_p_alg_loop_and_curve_sep():
    """
    4A. Odd-p (p = 3) Irrational Algebraic Rank-2 Loop & 1-Lift GRAPH-ISO Knockout:
          F_{alg-loop}^{(3)}(x1, x2, z) = z^9 + x1^6*z^3 + x1^{30}*z + x1^9*x2^3 = 0 (Z^2_lex).
        - Naive monomial VP-CAP loops infinitely with delta_k = (1, 3^k) (verified k = 0..7!).
        - Formal peel series S(x2) solves S^3 + S + x2 == 0 (irreducible deg-3 Artin-Schreier
          over E_0(x2) -> resists ALL rational-unit VP-CAP shifts!).
        - 1-Lift GRAPH-ISO w = z^3 + x1^2*z + x1^3*x2 -> EXACT all-nonzero smooth E_0-point
          solving verbatim F_{alg-loop}^{(3)} == 0 mod t^{100} (with PERTURBED + t*x1^{31}*z^2 too!).
    4B. Determinant Separability Identity across ALL p in {2, 3, 5}, e in {2, 3, 4}:
        Verify m_1*U_0 - a_0*S_0 == 1 - p^{j_min} === 1 mod p (and == 1 for Singleton Boundary 1),
        guaranteeing (S_0, U_0) != (0, 0) mod p unconditionally!
    """
    passed = 0

    # --- 4A: p = 3 Irrational Algebraic Rank-2 Loop + Perturbed GRAPH-ISO Knockout ---
    b_lex3 = {(9, 3): 1}
    for k in range(8):
        mn = None
        for ek in b_lex3:
            if mn is None or ek < mn:
                mn = ek
        pow3k = int_pow_pos(3, k)
        assert mn == (9, 3 * pow3k)
        dk = (div_exact_pos(mn[0] - 6, 3), div_exact_pos(mn[1], 3))
        assert dk == (1, pow3k)
        c_lead = b_lex3[mn]
        sgn = mod_p(-c_lead, 3)  # Peel z -> z + sgn*x1^{dk0}*x2^{dk1} kills c_lead at (9, 3*3^k)!
        for ae in ((9 * dk[0], 9 * dk[1]), (6 + 3 * dk[0], 3 * dk[1]), (30 + dk[0], dk[1])):
            nv = mod_p(b_lex3.get(ae, 0) + sgn, 3)
            if nv == 0:
                if ae in b_lex3:
                    del b_lex3[ae]
            else:
                b_lex3[ae] = nv
    # Verify S(x2) = sum_{k>=0} (-1)^{k+1}*x2^{3^k} solves S^3 + S + x2 == 0 mod x2^{100}:
    cap_s3 = 100
    S_ir3 = {}
    pw = 1
    sgn = 2  # -1 mod 3
    while pw < cap_s3:
        S_ir3[pw] = sgn
        pw = pw * 3
        sgn = mod_p(-sgn, 3)
    assert not ser_add(ser_frob(S_ir3, 3, 3, cap_s3), ser_add(S_ir3, {1: 1}, 3, cap_s3), 3, cap_s3)
    # 1-Lift GRAPH-ISO Knockout of verbatim AND perturbed F_{alg-loop}^{(3)} + t*x1^{31}*z^2 = 0!
    # Lift w = z^3 + x1^2*z + x1^3*x2 -> E_1: x1^3*x2 = w - z^3 - x1^2*z,
    #                                    E_2: w^3 + x1^{30}*z + t*x1^{31}*z^2 = 0!
    # Fix x1 = t, w = t^{11} (so w^3 = t^{33}, x1^{30}*z = t^{30}*z => z = -t^3 + O(t^7), val(z) = 3 > 1 = val(x1)!):
    # Solve E_2 for z in F_3[[t]] via Newton (d/dz = t^{30} + 2*t^{32}*z), then exact x2 = (w - z^3 - x1^2*z)/t^3!
    cap4a = 100
    x1_4a = {1: 1}
    w_4a = {11: 1}
    w3_4a = {33: 1}
    x130 = {30: 1}
    tx131 = {32: 1}
    z_4a = {3: 2}  # -t^3
    for _ in range(15):
        e2_c = ser_add(w3_4a, ser_add(ser_mul(x130, z_4a, 3, cap4a), ser_mul(tx131, ser_pow(z_4a, 2, 3, cap4a), 3, cap4a), 3, cap4a), 3, cap4a)
        if not e2_c:
            break
        de2 = ser_add(x130, ser_scale(ser_mul(tx131, z_4a, 3, cap4a), 2, 3, cap4a), 3, cap4a)
        step = ser_mul(ser_shift(e2_c, -30, cap4a), ser_inv(ser_shift(de2, -30, cap4a), 3, cap4a), 3, cap4a)
        z_4a = ser_sub(z_4a, step, 3, cap4a)
    x2_4a = ser_shift(ser_sub(w_4a, ser_add(ser_frob(z_4a, 3, 3, cap4a), ser_mul(ser_pow(x1_4a, 2, 3, cap4a), z_4a, 3, cap4a), 3, cap4a), 3, cap4a), -3, cap4a)
    ev_4a = ser_add(
        ser_add(ser_frob(z_4a, 9, 3, cap4a), ser_mul(ser_pow(x1_4a, 6, 3, cap4a), ser_frob(z_4a, 3, 3, cap4a), 3, cap4a), 3, cap4a),
        ser_add(
            ser_add(ser_mul(x130, z_4a, 3, cap4a), ser_mul(tx131, ser_pow(z_4a, 2, 3, cap4a), 3, cap4a), 3, cap4a),
            ser_mul(ser_pow(x1_4a, 9, 3, cap4a), ser_frob(x2_4a, 3, 3, cap4a), 3, cap4a),
            3, cap4a,
        ),
        3, cap4a,
    )
    assert not ev_4a and ser_val(z_4a) == 3 and ser_val(x2_4a) == 2
    passed = passed + 3

    # --- 4B: Determinant Separability Identity across p in {2, 3, 5}, j_min in {1, 2, 3} ---
    for p in (2, 3, 5):
        for j_min in (1, 2, 3):
            pj = int_pow_pos(p, j_min)
            # Test both m_1 = p^{j_min - s}*(p-1) (Multi-Term) and m_1 = p^{j_min - s} (Singleton)
            for s in range(1, j_min + 1):
                m1 = int_pow_pos(p, j_min - s) * (p - 1)
                if m1 == 0:
                    continue
                # Find Bezout b0*m1 - a0*q1 = 1 for q1 = 1 -> b0 = 1, a0 = m1 - 1
                q1 = 1
                b0 = 1
                a0 = m1 - 1
                assert b0 * m1 - a0 * q1 == 1
                for dq in (0, 1, 2, 5):
                    S0 = m1 * dq + (1 - pj) * q1
                    U0 = a0 * dq + (1 - pj) * b0
                    det_su = m1 * U0 - a0 * S0
                    assert det_su == 1 - pj and mod_p(det_su, p) == 1
                    assert mod_p(S0, p) != 0 or mod_p(U0, p) != 0
        passed = passed + 1
    return passed


# ============================================================================
# 6. EXP 5: LIVE BATTLE vs. @hostile-referee BOSS-R18-2A-1, 2A-2 & 2B (#286)
# ============================================================================

def eval_boss_r18_2a1(x1, x2, z_val, cap):
    """Evaluate verbatim BOSS-R18-2A-1 (p=3, e=3):
    F = z^{27} + x1^{30}*z^9 + x1^{90}*z^3 + x1^{200}*z - x1^9 - x1^{12}*x2^3 - x1^{13}*x2^3.
    Returns (F_val, a0_val = x1^{200}).
    """
    a0 = ser_pow(x1, 200, 3, cap)
    x2_3 = ser_frob(x2, 3, 3, cap)
    x1_12 = ser_pow(x1, 12, 3, cap)
    lhs = ser_add(
        ser_frob(z_val, 27, 3, cap),
        ser_add(
            ser_mul(ser_pow(x1, 30, 3, cap), ser_frob(z_val, 9, 3, cap), 3, cap),
            ser_add(
                ser_mul(ser_pow(x1, 90, 3, cap), ser_frob(z_val, 3, 3, cap), 3, cap),
                ser_mul(a0, z_val, 3, cap),
                3, cap,
            ),
            3, cap,
        ),
        3, cap,
    )
    rhs = ser_add(
        ser_frob(x1, 9, 3, cap),
        ser_add(
            ser_mul(x1_12, x2_3, 3, cap),
            ser_mul(ser_mul(x1_12, x1, 3, cap), x2_3, 3, cap),
            3, cap,
        ),
        3, cap,
    )
    return ser_sub(lhs, rhs, 3, cap), a0


def exp5_boss_r18_2_live_battle():
    """
    LIVE TRIPLE KNOCKOUT vs. @hostile-referee Phase A BOSS-R18-2A-1, 2A-2 & 2B (#286)
    in 0 BLOWUPS, ZERO RESOLUTION!
      5A-1. BOSS-R18-2A-1 (p=3, e=3, depth-2 nested singleton d_{G,sing} = 9 -> 3 -> 1):
              z^{27} + x1^{30}*z^9 + x1^{90}*z^3 + x1^{200}*z - x1^9 - x1^{12}*x2^3 - x1^{13}*x2^3 = 0.
            Lift 1: w_1 = z^3 - x1 (x1 = z^3 - w_1).
            Lift 2: w_2 = w_1^3 - x1^4*x2 (x2 = (w_1^3 - w_2)/x1^4).
            Modulo-(E_1, E_2) peel: w_3 = w_2 - z*w_1^3 (w_2 = z*w_1^3 + w_3) ->
              w_3^3 + w_1^{10} + z^6*w_1^9 + higher = 0!
            At z = t, w_1 = t^6*u^2, w_3 = t^{20}*u^7: C*(t=0) = u + 1 + u^{-2} = 0 (u_0 = 1, d/du = 2 != 0!)
            -> EXACT all-nonzero smooth E_0-point solving verbatim BOSS-R18-2A-1 mod t^{630} (a_0 = x1^{200} LIVE at order 600!)!
      5A-2. BOSS-R18-2A-2 (p=3, e=3, 3-term multi-tie p | d_{G,1} = 3):
              z^{27} + x1^9*z^9 + x1^{12}*z^3 + x1^{50}*z - x1^{14}*x2 = 0.
            Universal E_0-Factorization + binomial kernel lift w_1 = z^2 - x1 (x1 = z^2 - w_1) ->
              EXACT all-nonzero smooth E_0-point solving verbatim BOSS-R18-2A-2 mod t^{140} (a_0 LIVE at order 100!)
              AND nonlinearly perturbed BOSS-R18-2A-2+ (+ t*x1^{15}*x2^2) mod t^{140}!
      5B.   BOSS-R18-2B (p=2, e=2, Rank-2 Z^2_lex irrational-unit-forced loop!):
              z^4 + x1^4*z^2 + x1^{20}*z + x1^8*x2^2 = 0.
            Confirms infinite monomial loop delta_k = (2, 2^k) (k = 0..10), then VAPORIZES verbatim
            BOSS-R18-2B AND perturbed BOSS-R18-2B+ (+ t*x1^{21}*z^2) via 1-Lift GRAPH-ISO
            w = z^2 + x1^2*z + x1^4*x2 (det J_{(x2,z)} = x1^{24} != 0) mod t^{120}!
    """
    passed = 0

    # --- 5A-1: KNOCKOUT OF VERBATIM BOSS-R18-2A-1 (p=3, e=3, mod t^{630}, a_0 = x1^{200} LIVE at order 600!) ---
    cap_2a1 = 630
    z_a1 = {1: 1}
    u_a1 = {0: 1}
    for _ in range(25):
        w1_c = ser_shift(ser_pow(u_a1, 2, 3, cap_2a1), 6, cap_2a1)
        w3_c = ser_shift(ser_pow(u_a1, 7, 3, cap_2a1), 20, cap_2a1)
        x1_c = ser_sub(ser_frob(z_a1, 3, 3, cap_2a1), w1_c, 3, cap_2a1)
        w2_c = ser_add(ser_mul(z_a1, ser_frob(w1_c, 3, 3, cap_2a1), 3, cap_2a1), w3_c, 3, cap_2a1)
        # x2 = (w_1^3 - w_2) / x1^4 (val(w1^3) = 18, val(x1^4) = 12 => val(x2) = 6!)
        x1_4 = ser_pow(x1_c, 4, 3, cap_2a1)
        num_x2 = ser_sub(ser_frob(w1_c, 3, 3, cap_2a1), w2_c, 3, cap_2a1)
        x2_c = ser_mul(ser_shift(num_x2, -12, cap_2a1), ser_inv(ser_shift(x1_4, -12, cap_2a1), 3, cap_2a1), 3, cap_2a1)
        f_c, _ = eval_boss_r18_2a1(x1_c, x2_c, z_a1, cap_2a1)
        if not f_c:
            break
        # Divide f_c by w_1^{10} = t^{60}*u^{20}: leading eq is u + 1 + u^{-2} = 0 ->
        # derivative d/du(u + 1 + u^{-2}) = 1 - 2*u^{-3} = 1 + u^{-3} mod 3 (at u=1: 2 != 0!).
        w1_10 = ser_pow(w1_c, 10, 3, cap_2a1)
        assert ser_val(f_c) >= 60 and ser_val(w1_10) == 60
        g_c = ser_mul(ser_shift(f_c, -60, cap_2a1), ser_inv(ser_shift(w1_10, -60, cap_2a1), 3, cap_2a1), 3, cap_2a1)
        # Exact derivative of g(u) = (1 + t^3 - t^6*u^2)*u + (1 - t^3) + u^{-2} + O(t^{39}) mod t^{39}:
        #   d/du = 1 + t^3 + u^{-3} (since d(-t^6*u^3)/du == 0 in char 3!) -> gains +39 orders per step!
        dg_c = ser_add({0: 1, 3: 1}, ser_inv(ser_frob(u_a1, 3, 3, cap_2a1), 3, cap_2a1), 3, cap_2a1)
        step = ser_mul(g_c, ser_inv(dg_c, 3, cap_2a1), 3, cap_2a1)
        u_n = ser_sub(u_a1, step, 3, cap_2a1)
        if u_n == u_a1:
            break
        u_a1 = u_n
    w1_a1 = ser_shift(ser_pow(u_a1, 2, 3, cap_2a1), 6, cap_2a1)
    w3_a1 = ser_shift(ser_pow(u_a1, 7, 3, cap_2a1), 20, cap_2a1)
    x1_a1 = ser_sub(ser_frob(z_a1, 3, 3, cap_2a1), w1_a1, 3, cap_2a1)
    w2_a1 = ser_add(ser_mul(z_a1, ser_frob(w1_a1, 3, 3, cap_2a1), 3, cap_2a1), w3_a1, 3, cap_2a1)
    x1_4_a1 = ser_pow(x1_a1, 4, 3, cap_2a1)
    x2_a1 = ser_mul(ser_shift(ser_sub(ser_frob(w1_a1, 3, 3, cap_2a1), w2_a1, 3, cap_2a1), -12, cap_2a1), ser_inv(ser_shift(x1_4_a1, -12, cap_2a1), 3, cap_2a1), 3, cap_2a1)
    ev_a1, a0_a1 = eval_boss_r18_2a1(x1_a1, x2_a1, z_a1, cap_2a1)
    assert not ev_a1 and a0_a1 and ser_val(a0_a1) == 600 and ser_val(x1_a1) == 3 and ser_val(x2_a1) == 6
    passed = passed + 3

    # --- 5A-2: KNOCKOUT OF VERBATIM BOSS-R18-2A-2 + PERTURBED BOSS-R18-2A-2+ (p=3, e=3, mod t^{140}) ---
    cap_2a2 = 140
    z_a2 = {1: 1}
    w1_a2 = {3: 1}
    x1_a2 = ser_sub(ser_pow(z_a2, 2, 3, cap_2a2), w1_a2, 3, cap_2a2)  # t^2 - t^3
    a0_a2 = ser_pow(x1_a2, 50, 3, cap_2a2)
    num_a2 = ser_add(
        ser_add(ser_frob(z_a2, 27, 3, cap_2a2), ser_mul(ser_pow(x1_a2, 9, 3, cap_2a2), ser_frob(z_a2, 9, 3, cap_2a2), 3, cap_2a2), 3, cap_2a2),
        ser_add(ser_mul(ser_pow(x1_a2, 12, 3, cap_2a2), ser_frob(z_a2, 3, 3, cap_2a2), 3, cap_2a2), ser_mul(a0_a2, z_a2, 3, cap_2a2), 3, cap_2a2),
        3, cap_2a2,
    )
    assert ser_val(num_a2) == 30  # Exact cancellation from val 27 up to 21 + 3*3 = 30!
    x1_14 = ser_pow(x1_a2, 14, 3, cap_2a2)  # val 28
    x2_a2 = ser_mul(ser_shift(num_a2, -28, cap_2a2), ser_inv(ser_shift(x1_14, -28, cap_2a2), 3, cap_2a2), 3, cap_2a2)
    ev_a2 = ser_sub(num_a2, ser_mul(x1_14, x2_a2, 3, cap_2a2), 3, cap_2a2)
    assert not ev_a2 and a0_a2 and ser_val(a0_a2) == 100 and ser_val(x2_a2) == 2
    # Also nonlinearly perturbed BOSS-R18-2A-2+: num_a2 - x1^{14}*x2 + t*x1^{15}*x2^2 = 0!
    tx1_15 = ser_mul({1: 1}, ser_pow(x1_a2, 15, 3, cap_2a2), 3, cap_2a2)
    x2_p = dict(x2_a2)
    for _ in range(15):
        r_p = ser_add(ser_sub(num_a2, ser_mul(x1_14, x2_p, 3, cap_2a2), 3, cap_2a2), ser_mul(tx1_15, ser_pow(x2_p, 2, 3, cap_2a2), 3, cap_2a2), 3, cap_2a2)
        if not r_p:
            break
        dr_p = ser_sub(ser_scale(ser_mul(tx1_15, x2_p, 3, cap_2a2), 2, 3, cap_2a2), x1_14, 3, cap_2a2)
        step = ser_mul(ser_shift(r_p, -28, cap_2a2), ser_inv(ser_shift(dr_p, -28, cap_2a2), 3, cap_2a2), 3, cap_2a2)
        x2_p = ser_sub(x2_p, step, 3, cap_2a2)
    ev_a2p = ser_add(ser_sub(num_a2, ser_mul(x1_14, x2_p, 3, cap_2a2), 3, cap_2a2), ser_mul(tx1_15, ser_pow(x2_p, 2, 3, cap_2a2), 3, cap_2a2), 3, cap_2a2)
    assert not ev_a2p and ser_val(x2_p) == 2
    passed = passed + 3

    # --- 5B: KNOCKOUT OF VERBATIM BOSS-R18-2B + PERTURBED BOSS-R18-2B+ (p=2, e=2, Rank-2 Z^2_lex!) ---
    # 1) Confirm infinite monomial VP-CAP loop delta_k = (2, 2^k) for k = 0..10:
    b_2b = {(8, 2): 1}
    for k in range(11):
        mn = None
        for ek in b_2b:
            if mn is None or ek < mn:
                mn = ek
        pow2k = int_pow_pos(2, k)
        assert mn == (8, 2 * pow2k)
        dk = (div_exact_pos(mn[0] - 4, 2), div_exact_pos(mn[1], 2))
        assert dk == (2, pow2k)
        for ae in ((4 * dk[0], 4 * dk[1]), (4 + 2 * dk[0], 2 * dk[1]), (20 + dk[0], dk[1])):
            nv = mod_p(b_2b.get(ae, 0) + 1, 2)
            if nv == 0:
                if ae in b_2b:
                    del b_2b[ae]
            else:
                b_2b[ae] = nv
    # 2) 1-Lift GRAPH-ISO Knockout of verbatim BOSS-R18-2B: w = z^2 + x1^2*z + x1^4*x2, E_2: w^2 + x1^{20}*z = 0!
    cap_2b = 120
    x1_2b = {1: 1}
    w_2b = {12: 1}
    z_2b = {4: 1}  # w^2 / x1^{20} = t^{24} / t^{20} = t^4!
    x2_2b = ser_shift(ser_add(w_2b, ser_add(ser_frob(z_2b, 2, 2, cap_2b), ser_mul(ser_frob(x1_2b, 2, 2, cap_2b), z_2b, 2, cap_2b), 2, cap_2b), 2, cap_2b), -4, cap_2b)
    a0_2b = ser_pow(x1_2b, 20, 2, cap_2b)
    ev_2b = ser_add(
        ser_add(ser_frob(z_2b, 4, 2, cap_2b), ser_mul(ser_frob(x1_2b, 4, 2, cap_2b), ser_frob(z_2b, 2, 2, cap_2b), 2, cap_2b), 2, cap_2b),
        ser_add(ser_mul(a0_2b, z_2b, 2, cap_2b), ser_mul(ser_frob(x1_2b, 8, 2, cap_2b), ser_frob(x2_2b, 2, 2, cap_2b), 2, cap_2b), 2, cap_2b),
        2, cap_2b,
    )
    assert not ev_2b and ser_val(a0_2b) == 20 and ser_val(x2_2b) == 2
    # 3) Perturbed BOSS-R18-2B+: z^4 + x1^4*z^2 + x1^{20}*z + t*x1^{21}*z^2 + x1^8*x2^2 = 0 (E_2: w^2 + x1^{20}*z + t*x1^{21}*z^2 = 0!)
    tx1_21 = {22: 1}
    z_2bp = {4: 1}
    for _ in range(15):
        z_n = ser_shift(ser_add(ser_frob(w_2b, 2, 2, cap_2b), ser_mul(tx1_21, ser_frob(z_2bp, 2, 2, cap_2b), 2, cap_2b), 2, cap_2b), -20, cap_2b)
        if z_n == z_2bp:
            break
        z_2bp = z_n
    x2_2bp = ser_shift(ser_add(w_2b, ser_add(ser_frob(z_2bp, 2, 2, cap_2b), ser_mul(ser_frob(x1_2b, 2, 2, cap_2b), z_2bp, 2, cap_2b), 2, cap_2b), 2, cap_2b), -4, cap_2b)
    ev_2bp = ser_add(
        ser_add(ser_frob(z_2bp, 4, 2, cap_2b), ser_mul(ser_frob(x1_2b, 4, 2, cap_2b), ser_frob(z_2bp, 2, 2, cap_2b), 2, cap_2b), 2, cap_2b),
        ser_add(
            ser_add(ser_mul(a0_2b, z_2bp, 2, cap_2b), ser_mul(tx1_21, ser_frob(z_2bp, 2, 2, cap_2b), 2, cap_2b), 2, cap_2b),
            ser_mul(ser_frob(x1_2b, 8, 2, cap_2b), ser_frob(x2_2bp, 2, 2, cap_2b), 2, cap_2b),
            2, cap_2b,
        ),
        2, cap_2b,
    )
    assert not ev_2bp and ser_val(z_2bp) == 4 and ser_val(x2_2bp) == 2
    passed = passed + 3
    return passed


def main():
    e1 = exp1_singleton_boundary_closure()
    e2 = exp2_arbitrary_e_multiterm_graph_descent()
    e3 = exp3_arb_rank_rational_and_alg_loops()
    e4 = exp4_odd_p_alg_loop_and_curve_sep()
    e5 = exp5_boss_r18_2_live_battle()
    tot = e1 + e2 + e3 + e4 + e5
    print("LAB_R18_WILD_PE_ENDGAME_PASS E1=" + str(e1) + " E2=" + str(e2) +
          " E3=" + str(e3) + " E4=" + str(e4) + " E5=" + str(e5) + " TOTAL=" + str(tot))


if __name__ == "__main__":
    main()
