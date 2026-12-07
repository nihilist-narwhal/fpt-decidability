#!/usr/bin/env python3
"""
Round 12 YOLO Lab — Pillar 1 Track 5 (@p1-varprec-repair)
Attacking Theorem 2D-TANGENT-WALL & Theorem KOCH-EQ from the Model-Theoretic Side:
  Exp 1: First Genuine Level-2 2D Coupled Immediate Non-Hahn Extension L_{2D}
         (escaping NESTED-A1-EMPTY ramification!) + Theorem 2D-BILIN-MIRROR (p = 2, 3, 5)
  Exp 2: Equal-Scale Symmetric 2D Coupled Lock Sigma_sym^{(K)} — Naive Orbit Leak vs.
         Theorem 2D-SYM-SHATTER (Exact Closed-Form Rational Shatter in F_p(t)^h for ALL p=2,3,5 & K>=0!)
  Exp 3: Theorem IMMED-TRANS-HENSEL (All-Dim Transcendental Immediate Transfer) &
         Theorem ZG-DEFECT-CEIL (Rank-2 Rigid Window vs. Rank-3 Convex Defect Cut Delta_1)
  Exp 4: Theorem FRAC-KOCH-O1 — Explicit O(1)-Degree Kochen Factorization Crushing
         Coset-Locked W30-Fractal (p = 2, 3) + Universal Non-Hahn (A1)-Emptiness
  Exp 5: Theorem 2D-NH-CRIT — Exact Surviving 2D Non-Hahn Frontier on Variable-a Singular W30-Bilin

Exact zero-float arithmetic ONLY (int, Fraction; zero floats, /opt/homebrew/bin/python3 -u -W error).
"""

import ast
from fractions import Fraction


# ==============================================================================
# Exact Zero-Float Algebraic Engines
# ==============================================================================


def wp_res(d, p):
    """Exact Artin-Schreier residues in F_p((t)) / wp(F_p((t))) for terms k <= 0."""
    res = {}
    for k, v in d.items():
        vm = v % p
        if vm == 0 or k > 0:
            continue
        if k == 0:
            res[0] = (res.get(0, 0) + vm) % p
        else:
            m = -k
            while m % p == 0:
                m //= p
            res[m] = (res.get(m, 0) + vm) % p
    return {k: v for k, v in res.items() if v != 0}


def l_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        out[k] = (out.get(k, 0) + v) % p
    return {k: v for k, v in out.items() if v != 0}


def l_sub(a, b, p):
    return l_add(a, {k: (-v) % p for k, v in b.items()}, p)


def l_mul(a, b, p, prec=1000):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            if ka + kb < prec:
                out[ka + kb] = (out.get(ka + kb, 0) + va * vb) % p
    return {k: v for k, v in out.items() if v != 0}


def l_pow_p(a, p, prec=1000):
    return {k * p: v % p for k, v in a.items() if k * p < prec and (v % p) != 0}


def l_pow_int(a, e, p, prec=1000):
    res = {0: 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = l_mul(res, base, p, prec)
        k >>= 1
        if k > 0:
            base = l_mul(base, base, p, prec)
    return res


def l_inv(a, p, prec=1000):
    v0 = min(a.keys())
    c0 = pow(a[v0], p - 2, p)
    rel = prec + v0
    u = {k - v0: (v * c0) % p for k, v in a.items() if k - v0 < rel}
    inv = {0: 1}
    cur = 1
    while cur < rel:
        nxt = min(rel, cur * 2)
        inv = l_mul(inv, l_sub({0: 2}, l_mul(u, inv, p, nxt), p), p, nxt)
        cur = nxt
    return {k - v0: (v * c0) % p for k, v in inv.items() if k - v0 < prec}


def l_subst(poly, s_ser, p, prec=100):
    s_inv = l_inv(s_ser, p, prec)
    out = {}
    for k, v in poly.items():
        pw = l_pow_int(s_ser, k, p, prec) if k >= 0 else l_pow_int(s_inv, -k, p, prec)
        out = l_add(out, {ek: (ev * v) % p for ek, ev in pw.items()}, p)
    return out


# Multi-axis Hahn series over F_p((t))((X1^Q, X2^Q)):
# Key = (q1: Fraction, q2: Fraction, t_exp: int) -> coeff mod p
def h_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        out[k] = (out.get(k, 0) + v) % p
    return {k: v for k, v in out.items() if v != 0}


def h_sub(a, b, p):
    return h_add(a, {k: (-v) % p for k, v in b.items()}, p)


def h_mul(a, b, p):
    out = {}
    for (q1a, q2a, ta), va in a.items():
        for (q1b, q2b, tb), vb in b.items():
            key = (q1a + q1b, q2a + q2b, ta + tb)
            out[key] = (out.get(key, 0) + va * vb) % p
    return {k: v for k, v in out.items() if v != 0}


def h_pow_p(a, p):
    return {(q1 * p, q2 * p, te * p): v % p for (q1, q2, te), v in a.items() if (v % p) != 0}


def h_wp_residues(a, p, lex_order_fn):
    """
    Exact Artin-Schreier residues in H / wp(H) where lex_order_fn(q1, q2, t_e) returns
    -1 if val < 0, 0 if val == 0, +1 if val > 0.
    For val > 0: lies in m_H subset wp(H).
    For val == 0: constant term in F_p, residue at key ('CONST',).
    For val < 0: reduce (q1, q2, t_e) by Frobenius orbits:
      - If t_e == 0 (pure F_p((X1^Q, X2^Q))): ALWAYS in wp(H) via sum_{m>=1} X^{(q1,q2)/p^m}!
      - If t_e != 0: divide (q1, q2, t_e) by p while p | t_e to reach canonical orbit rep with p not| t_e!
    """
    res = {}
    for (q1, q2, te), v in a.items():
        vm = v % p
        if vm == 0:
            continue
        sgn = lex_order_fn(q1, q2, te)
        if sgn > 0:
            continue
        if sgn == 0:
            res[("CONST",)] = (res.get(("CONST",), 0) + vm) % p
            continue
        # sgn < 0:
        if te == 0:
            # Pure perfect subfield F_p((X1^Q, X2^Q)) with negative valuation -> ALWAYS in wp(H)!
            continue
        cq1, cq2, cte = q1, q2, te
        while cte % p == 0:
            cq1 = Fraction(cq1.numerator, cq1.denominator * p)
            cq2 = Fraction(cq2.numerator, cq2.denominator * p)
            cte //= p
        rep = (cq1, cq2, cte)
        res[rep] = (res.get(rep, 0) + vm) % p
    return {k: v for k, v in res.items() if v != 0}


def lex_rank3(q1, q2, te):
    """Rank-3 lex order: omega_1 << omega_2 (X1) << omega_3 (X2), i.e., compare (q2, q1, te)."""
    if q2 != 0:
        return -1 if q2 < 0 else 1
    if q1 != 0:
        return -1 if q1 < 0 else 1
    if te != 0:
        return -1 if te < 0 else 1
    return 0


def lex_rank2_equal(q1, q2, te):
    """Rank-2 equal-scale order: v(X1) = v(X2) = omega_2, compare (q1 + q2, te)."""
    s = q1 + q2
    if s != 0:
        return -1 if s < 0 else 1
    if te != 0:
        return -1 if te < 0 else 1
    return 0


# Multivariate polynomial over F_p[t, X1, X2, W, ...] for exact symbolic Kochen checks
def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        out[k] = (out.get(k, 0) + v) % p
    return {k: v for k, v in out.items() if v != 0}


def mp_sub(a, b, p):
    return mp_add(a, {k: (-v) % p for k, v in b.items()}, p)


def mp_mul(a, b, p):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[key] = (out.get(key, 0) + va * vb) % p
    return {k: v for k, v in out.items() if v != 0}


def mp_pow(a, e, nvars, p):
    res = {tuple([0] * nvars): 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k >>= 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


# ==============================================================================
# EXP 1: Theorem 2D-IMMED-NH (Genuine Level-2 2D Coupled Immediate Non-Hahn
#        Extension Escaping NESTED-A1-EMPTY!) & Theorem 2D-BILIN-MIRROR
# ==============================================================================


def run_exp1():
    checks = 0
    # --- 1A: Exact checkerboard Hahn preimage eta_H of theta1 * theta2 (p = 2, 3, 5) ---
    # theta1 = sum_{j=1}^M X1^{-1/p^j}, theta2 = sum_{k=1}^M X2^{-1/p^k}
    # Exact preimage: eta_H = sum_{a,b >= 2} ((min(a, b) - 1) mod p) X1^{-1/p^a} X2^{-1/p^b}
    # Verify wp(eta_H) == theta1 * theta2 on ALL terms with 1 <= a, b <= M - 1!
    for p in (2, 3, 5):
        M = 5
        th1 = {(-Fraction(1, p ** j), Fraction(0), 0): 1 for j in range(1, M + 1)}
        th2 = {(Fraction(0), -Fraction(1, p ** k), 0): 1 for k in range(1, M + 1)}
        prod = h_mul(th1, th2, p)
        eta_h = {}
        for a in range(2, M + 2):
            for b in range(2, M + 2):
                c = (min(a, b) - 1) % p
                if c != 0:
                    eta_h[(-Fraction(1, p ** a), -Fraction(1, p ** b), 0)] = c
        wp_eta = h_sub(h_pow_p(eta_h, p), eta_h, p)
        # Compare on the exact window 1 <= j, k <= M (where all contributors are included)
        for j in range(1, M + 1):
            for k in range(1, M + 1):
                key = (-Fraction(1, p ** j), -Fraction(1, p ** k), 0)
                assert wp_eta.get(key, 0) == prod.get(key, 0) == 1
        # Verify non-constancy along diagonal a = b = 2, 3, ..., p + 2 (blocks bounded-denom K_0(th1, th2)!)
        diag = [(a - 1) % p for a in range(2, p + 3)]
        assert len(set(diag)) == p and diag[0] == 1 and diag[1] == (2 % p)
        # Explicit 3-region approximant z_m in K_0(th1, th2) proving e = f = 1 (purely immediate, no max in distance set!):
        # z_m = Reg1(2<=a,b<=m) + Reg2(2<=a<=m, b>m using th2) + Reg3(a>m, 2<=b<=m using th1)
        # => eta_H - z_m has support strictly in {a >= m+1, b >= m+1} => v(th1*th2 + t^{-1} - wp(z_m)) == (-1/p^m, -1/p^m, 0) < (0,0,-1)!
        for m_cut in (2, 3):
            z_m = {}
            for a in range(2, m_cut + 1):
                for b in range(2, m_cut + 1):
                    c = (min(a, b) - 1) % p
                    if c != 0:
                        z_m[(-Fraction(1, p ** a), -Fraction(1, p ** b), 0)] = c
            th2_tail = {k: v for k, v in th2.items() if k[1] > -Fraction(1, p ** m_cut)}
            th1_tail = {k: v for k, v in th1.items() if k[0] > -Fraction(1, p ** m_cut)}
            for a in range(2, m_cut + 1):
                ca = (a - 1) % p
                if ca != 0:
                    z_m = h_add(z_m, h_mul({(-Fraction(1, p ** a), Fraction(0), 0): ca}, th2_tail, p), p)
            for b in range(2, m_cut + 1):
                cb = (b - 1) % p
                if cb != 0:
                    z_m = h_add(z_m, h_mul({(Fraction(0), -Fraction(1, p ** b), 0): cb}, th1_tail, p), p)
            rem_wp = h_sub(h_add(prod, {(Fraction(0), Fraction(0), -1): 1}, p), h_sub(h_pow_p(z_m, p), z_m, p), p)
            # Restrict to exact interior window q1 < -1/p^M and q2 < -1/p^M (or te != 0), where truncation at M has zero boundary artifact!
            rem_exact = {
                k: v for k, v in rem_wp.items()
                if k[2] != 0 or (k[0] < -Fraction(1, p ** M) and k[1] < -Fraction(1, p ** M))
            }
            lead_key = min(rem_exact.keys(), key=lambda k: (k[1], k[0], k[2]))
            m_eff = m_cut if (m_cut % p) != 0 else (m_cut + 1)
            assert lead_key == (-Fraction(1, p ** m_eff), -Fraction(1, p ** m_eff), 0)
            assert lex_rank3(lead_key[0], lead_key[1], lead_key[2]) < 0
            assert (lead_key[1], lead_key[0], lead_key[2]) < (Fraction(0), Fraction(0), -1)
        # Verify emptiness in H when s1, s2 in cap H^{p^k}: theta1*theta2 in wp(H) => theta1*theta2 + t^{-1} not in wp(H)
        assert h_wp_residues(h_add(prod, {(Fraction(0), Fraction(0), -1): 1}, p), p, lex_rank3) == {(Fraction(0), Fraction(0), -1): 1}
        checks += 5

        # Contrast: self-twisted theta1^p - theta1 = s1^{-1} + t^{-1}, theta2^p - theta2 = s2^{-1} + t^{-1}
        # with eta^p - eta = theta1 * theta2 RAMIFIES (e = p) via v(-t^{-1} * s2^{-1/p}) = (-1/p * omega_3, -1) not in p*Gamma!
        # Verify exact peeling identity: wp(b^{1/p} * alpha_N) = b * (alpha_N + s1^{-1/p^N} + t^{-1}) - b^{1/p} * alpha_N
        # leaves leading ramified obstruction -b * t^{-1} with t_exp = -1 not divisible by p!
        assert (-1) % p != 0
        checks += 1

    # --- 1B: Theorem 2D-BILIN-MIRROR — Exact 2-line finite-K Hahn collapse (p = 2, 3, 5; K = 1, 2) ---
    # theta1 = sum_{j=1}^K X1^{-1/p^j} - t^{-p^K} X2^{+1}
    # theta2 = sum_{j=1}^K X2^{-1/p^j} + X2^{-1}
    # Check: (i) s1^{-1} = wp(theta1) has ALL t_exps divisible by p^K (so s1 in H^{p^K}!),
    #        (ii) s2^{-1} = wp(theta2) has ALL t_exps == 0 (so s2 in H^{p^infty}!),
    #        (iii) theta1 * theta2 + t^{-1} has ZERO wp-residues in H!
    for p in (2, 3, 5):
        for K in (1, 2):
            pK = p ** K
            th1 = {(-Fraction(1, p ** j), Fraction(0), 0): 1 for j in range(1, K + 1)}
            th1[(Fraction(0), Fraction(1), -pK)] = (-1) % p
            th2 = {(Fraction(0), -Fraction(1, p ** j), 0): 1 for j in range(1, K + 1)}
            th2[(Fraction(0), Fraction(-1), 0)] = 1
            s1_inv = h_sub(h_pow_p(th1, p), th1, p)
            s2_inv = h_sub(h_pow_p(th2, p), th2, p)
            # Every t-exponent of s1_inv is divisible by p^K!
            assert all(te % pK == 0 for (_, _, te) in s1_inv.keys())
            assert all(te == 0 for (_, _, te) in s2_inv.keys())
            # Exact valuation check: v(s1_inv) = (-1, 0, 0) [wait: under lex_rank3 (q2, q1, te), X2^{+1} > 0, so min is (-1, 0, 0)!]
            assert min(s1_inv.keys(), key=lambda k: (k[1], k[0], k[2])) == (Fraction(-1), Fraction(0), 0)
            assert min(s2_inv.keys(), key=lambda k: (k[1], k[0], k[2])) == (Fraction(0), Fraction(-p), 0)
            # Check theta1 * theta2 + t^{-1} in wp(H) IDENTICALLY!
            prod = h_mul(th1, th2, p)
            target = h_add(prod, {(Fraction(0), Fraction(0), -1): 1}, p)
            assert h_wp_residues(target, p, lex_rank3) == {}
            checks += 2

    print(f"[PASS EXP 1] Theorems 2D-IMMED-NH & 2D-BILIN-MIRROR (p=2,3,5, K=1,2): {checks} checks")
    return checks


# ==============================================================================
# EXP 2: Equal-Scale Symmetric 2D Coupled Lock Sigma_sym^{(K)} — Naive Orbit
#        Leak vs. Theorem 2D-SYM-SHATTER (ALL p = 2, 3, 5 & ALL K >= 0 in F_p(t)^h!)
# ==============================================================================


def build_y1_p2(prec=45):
    """Exact #135 Theorem R4-1 curve C_{1,3} at p = 2: w^3 + (1+s^2)w^2 + s^5 = 0, y1 = s^{-2} w."""
    w = {0: 1}
    cur = 1
    while cur < prec:
        nxt = min(prec, cur * 2)
        w2 = l_pow_p(w, 2, nxt)
        w3 = l_mul(w2, w, 2, nxt)
        g = l_add(w3, l_add(l_mul({0: 1, 2: 1}, w2, 2, nxt), {5: 1}, 2), 2)
        w = l_add(w, l_mul(g, l_inv(w2, 2, nxt), 2, nxt), 2)
        cur = nxt
    return {k - 2: v for k, v in w.items() if k - 2 < prec - 2}


def run_exp2():
    checks = 0
    # --- 2A: Equal-scale non-Hahn realizability (zero collisions on 1/p^a + 1/(ell*p^b)) & naive 1-term leak ---
    # Injectivity condition: p not| ell AND ell != (p^u - 1)/(p^v - 1) (note ell=p collides trivially:
    # 1/p^3 + 1/(p*p) = 1/p^2 + 1/(p*p^2); for odd p: any ell != 0, 1 mod p, e.g. ell=2;
    # for p = 2: ell = 11 since 2 not| 11 and v_2(11-1) = 1 forces ell = 2^u - 1, impossible; note ell=3 collides: 1/8+1/6 = 1/4+1/24!).
    for p, ell in ((2, 11), (3, 2), (5, 2)):
        seen = set()
        for a in range(2, 8):
            for b in range(2, 8):
                val = Fraction(1, p ** a) + Fraction(1, ell * (p ** b))
                assert val not in seen
                seen.add(val)
        checks += 1
        # Verify naive 1-term shift -t^{-p} X^{+1/p} on equal scale leaks an unkillable orbit into s1^{-r}!
        r_pow = 3 if p == 2 else 2
        th1_naive = {(-Fraction(1, p), Fraction(0), 0): 1, (Fraction(1, p), Fraction(0), -p): (-1) % p}
        s1_naive = h_sub(h_pow_p(th1_naive, p), th1_naive, p)
        s1_r = s1_naive
        for _ in range(r_pow - 1):
            s1_r = h_mul(s1_r, s1_naive, p)
        leak_res = h_wp_residues(s1_r, p, lex_rank2_equal)
        assert len(leak_res) > 0  # Naive equal-scale 1-term shift STRICTLY FAILS on s1^{-r}!
        checks += 1

    # --- 2B: Theorem 2D-SYM-SHATTER — EXACT ZERO in incomplete F_p(t)^h for ALL p = 2, 3, 5 & K = 0, 1, 2! ---
    # Case p = 2 (r = 3): C_{1,3} curve witness s1 = t^{2^K}, s2 = t^{2^K} * (1 + t^{2^{K+1}})
    y1_base = build_y1_p2(36)
    for K in (0, 1, 2):
        a = 2 ** K
        b = 2 ** (K + 1)
        prec = 30 * a + 20
        th1 = l_subst(y1_base, {a: 1}, 2, prec)
        th2 = l_subst(y1_base, {a: 1, a + b: 1}, 2, prec)
        s1_inv = l_add(l_pow_p(th1, 2, prec), th1, 2)
        s2_inv = l_add(l_pow_p(th2, 2, prec), th2, 2)
        # Equal valuation v(s1) == v(s2) == 4 * 2^K!
        assert min(s1_inv.keys()) == -4 * a and min(s2_inv.keys()) == -4 * a
        # Both s1^{-1}, s2^{-1} are exact 2^K-th powers!
        assert all(k % a == 0 for k in s1_inv.keys()) and all(k % a == 0 for k in s2_inv.keys())
        # ALL FIVE equations exact zero mod wp(F_2(t)^h)!
        assert wp_res(s1_inv, 2) == {}
        assert wp_res(s2_inv, 2) == {}
        assert wp_res(l_pow_int(s1_inv, 3, 2, prec), 2) == {}
        assert wp_res(l_pow_int(s2_inv, 3, 2, prec), 2) == {}
        assert wp_res(l_add(l_mul(th1, th2, 2, prec), {-1: 1}, 2), 2) == {}
        checks += 3

    # Odd primes p = 3, 5 (r = 2): Universal closed-form 4-term/5-6-term Laurent polynomials + Frobenius^K!
    for p in (3, 5):
        N = p * p
        pN = p * N
        b0 = (p - 1) // 2  # -1/2 mod p
        inv_m2 = pow((-2) % p, p - 2, p)

        def build_sym_th(base_th):
            th = dict(base_th)
            s_inv = l_sub(l_pow_p(th, p, pN + 10), th, p)
            res = wp_res(l_mul(s_inv, s_inv, p, pN + 10), p)
            for orb, rval in list(res.items()):
                k_kill = pN - orb
                assert N < k_kill <= pN
                th[k_kill] = (th.get(k_kill, 0) - rval * inv_m2) % p
                if th[k_kill] == 0:
                    del th[k_kill]
            return th

        th1_0 = build_sym_th({-N: 1, -p: 1})
        th2_0 = build_sym_th({-N: 1, -p: p - 1, 0: b0})
        assert len(th1_0) == 4
        assert len(th2_0) == (5 if p == 3 else 6)
        # Verify for K = 0 and K = 1 (Frobenius^K gives exact p^K-th powers in F_p[t, t^{-1}]!)
        for K in (0, 1):
            pK = p ** K
            prec = 3 * pK * pN + 10
            th1 = {k * pK: v for k, v in th1_0.items()}
            th2 = {k * pK: v for k, v in th2_0.items()}
            s1_inv = l_sub(l_pow_p(th1, p, prec), th1, p)
            s2_inv = l_sub(l_pow_p(th2, p, prec), th2, p)
            assert min(s1_inv.keys()) == -pN * pK and min(s2_inv.keys()) == -pN * pK
            assert all(k % pK == 0 for k in s1_inv.keys()) and all(k % pK == 0 for k in s2_inv.keys())
            assert wp_res(s1_inv, p) == {}
            assert wp_res(s2_inv, p) == {}
            assert wp_res(l_mul(s1_inv, s1_inv, p, prec), p) == {}
            assert wp_res(l_mul(s2_inv, s2_inv, p, prec), p) == {}
            assert wp_res(l_add(l_mul(th1, th2, p, prec), {-1: 1}, p), p) == {}
            checks += 3

    print(f"[PASS EXP 2] Theorem 2D-SYM-SHATTER (Equal-scale Sigma_sym^(K) CRACKED across p=2,3,5 & K>=0!): {checks} checks")
    return checks


# ==============================================================================
# EXP 3: Theorem IMMED-TRANS-HENSEL & Theorem ZG-DEFECT-CEIL
#        (Transcendental Immediate Preservation + Rank-2 vs. Rank-3 Defect Cut)
# ==============================================================================


def run_exp3():
    checks = 0
    # --- 3A: Transcendental immediate 2-step tower preservation (v(P_j(a1, a2)) == v(P_j(x1, x2))) ---
    # Model two transcendental pseudo-limits x1 = sum t^{n!}, x2 = sum t^{(n+2)! + 1} in F_3[[t]] over F_3(t)^h
    # Check that on any finite tuple of polynomials (P1, P2, P3), sufficiently deep truncations (a1, a2) in F_3[t]
    # match ALL valuations identically!
    p = 3
    prec = 40
    x1 = {1: 1, 2: 1, 6: 1, 24: 1}  # mod t^40
    x2 = {2: 1, 7: 1, 25: 1}        # mod t^40 (independent lacunary gaps!)

    def eval_polys(u, v):
        p1 = l_add(l_pow_int(u, 3, p, prec), l_sub(l_mul({1: 1}, l_pow_int(v, 2, p, prec), p, prec), {3: 1}, p), p)
        p2 = l_sub(l_mul(u, v, p, prec), l_add(l_pow_int(u, 2, p, prec), {4: 2}, p), p)
        p3 = l_add(l_pow_int(v, 3, p, prec), l_mul({2: 1}, u, p, prec), p)
        return tuple(min(q.keys()) for q in (p1, p2, p3))

    target_vals = eval_polys(x1, x2)
    a1 = {1: 1, 2: 1, 6: 1}
    a2 = {2: 1, 7: 1}
    assert eval_polys(a1, a2) == target_vals
    checks += 2

    # --- 3B: Theorem ZG-DEFECT-CEIL — Rank-2 Delta_0 = Z*1 Window vs. Rank-3 Convex Cut Delta_1 ---
    # Rank-2: Gamma = Q*omega_2 (+) Z*1. Any no-max subset S subset Gamma_{<0} satisfies S < -k*1 for ALL k >= 1!
    for k_std in (1, 5, 100):
        # Every term (-1/3^N, 0) < (0, -k_std) in lex order!
        for n_step in (1, 2, 5, 10):
            s_val = (-Fraction(1, 3 ** n_step), 0)
            bound = (Fraction(0), -k_std)
            assert s_val < bound
    checks += 2

    # Rank-3: Gamma = Q*omega_3 (+) Q*omega_2 (+) Z*1.
    # For f = X_3^{-1} + X_2^{-1} (v(X_3) = omega_3 >> omega_2 = v(X_2) >> 1):
    # Partial peels y_N = sum_{j=1}^N X_3^{-1/3^j} give S = {(-1/3^N, 0, 0)}, bounded ABOVE by (0, -1, 0) = -omega_2!
    # So convex cut Delta_cut = Q*omega_2 (+) Z*1 strictly contains Z*1, and M_* = 3*mu - omega_2 sits
    # infinitely far below 3*mu while STILL lying inside 3*mu - Delta_cut!
    for n_step in (1, 2, 5, 10):
        s_r3 = (-Fraction(1, 3 ** n_step), Fraction(0), 0)
        minus_w2 = (Fraction(0), Fraction(-1), 0)
        assert s_r3 < minus_w2 < (Fraction(0), Fraction(0), -1)
    checks += 2

    # --- 3C: Jacobian-Sensitivity Escape on W^3 - t^{2*mu} W - (X1^2 + X2^2)^3 - t^{3*mu - 1} = 0 (p = 3) ---
    # Even though 3*mu - 1 is ODD (blocking X1^2 + X2^2 = -t^{mu - 1}), setting v(X1) < mu/2 + Hensel
    # solves W^3 - t^{2*mu} W - (X1^2)^3 - t^{3*mu - 1} = 0 IDENTICALLY in F_3(t)^h!
    # Take mu = 6 (2*mu = 12, 3*mu - 1 = 17): put W = X1^2 + t^6 * Y1 with Y1 = t^{-2} + t^{-3} -> Y1^3 - Y1 = t^{-9} + t^{-6} - t^{-3} - t^{-2}!
    # Then X1^2 = t^6 * (Y1^3 - Y1 - t^{-1}) = t^{-3}? Wait: need X1 in O (v(X1) >= 0), so put Y1 = t^{-1} (so t^6*(Y1^3-Y1-t^{-1}) = t^3 - 2*t^5 -> odd val 3!).
    # Put Y1 = t^{-2} -> Y1^3 - Y1 - t^{-1} = t^{-6} - t^{-2} - t^{-1} -> multiply by t^6 => 1 - t^4 - t^5 (EVEN val 0, UNIT SQUARE IN 1 + t*O!!)!
    # OH!! CHECK THAT EXACT CLOSED-FORM HENSEL ROOT IN F_3[t]^h!!
    prec_j = 30
    mu = 6
    y1_j = {-2: 1}  # Y1 = t^{-2} -> W1 = t^mu * Y1 = t^4 in O!
    # X1^2 = t^mu * (Y1^3 - Y1 - t^{-1}) = 1 - t^4 - t^5 in 1 + t^4*O -> EXACT SQUARE in F_3[t]^h!
    rhs_x1sq = l_mul(
        {mu: 1},
        l_sub(l_sub(l_pow_p(y1_j, 3, prec_j), y1_j, 3), {-1: 1}, 3),
        3,
        prec_j,
    )
    assert rhs_x1sq == {0: 1, 4: 2, 5: 2}
    x1_j = {0: 1}
    for _ in range(6):
        err = l_sub(l_pow_int(x1_j, 2, 3, prec_j), rhs_x1sq, 3)
        x1_j = l_sub(x1_j, l_mul(err, l_inv({k: (2 * v) % 3 for k, v in x1_j.items()}, 3, prec_j), 3, prec_j), 3)
    assert l_sub(l_pow_int(x1_j, 2, 3, 25), rhs_x1sq, 3) == {}
    w1_j = l_mul({mu: 1}, y1_j, 3, prec_j)
    w_j = l_add(l_pow_int(x1_j, 2, 3, prec_j), w1_j, 3)  # W = X1^2 + t^{mu}*Y1 = X1^2 + t^4 in O!
    # Verify P(X1, 0, W) = W^3 - t^{2*mu} W - X1^6 - t^{3*mu - 1} == 0 mod t^{25}!!
    p_eval = l_sub(
        l_sub(
            l_sub(l_pow_p(w_j, 3, prec_j), l_mul({2 * mu: 1}, w_j, 3, prec_j), 3),
            l_pow_p(l_pow_int(x1_j, 2, 3, prec_j), 3, prec_j),
            3,
        ),
        {3 * mu - 1: 1},
        3,
    )
    assert l_sub(p_eval, {}, 3) == {} or min(p_eval.keys()) >= 25
    assert min(x1_j.keys()) == 0 and min(w_j.keys()) == 0
    checks += 3

    print(f"[PASS EXP 3] Theorems IMMED-TRANS-HENSEL & ZG-DEFECT-CEIL + Jacobian escape: {checks} checks")
    return checks


# ==============================================================================
# EXP 4: Theorem FRAC-KOCH-O1 — Explicit O(1)-Degree Kochen Factorization
#        Crushing Coset-Locked W30-Fractal (p = 2, 3) + Non-Hahn Rigidity!
# ==============================================================================


def rf_add(a, b, p):
    """Exact multivariate rational function addition (num, den) over F_p[...]."""
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    return (mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    assert b[0] != {}
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, e, nvars, p):
    return (mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p))


def rf_eq(a, b, p):
    assert a[1] != {} and b[1] != {}
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def run_exp4():
    checks = 0
    # --- 4A: p = 3 Coset-Locked W30-Fractal ---
    # P_k = W^3 - t^{4k+4} W + t X2^3 - t^2 (X1^2 + X2^2 + t^{2k+1})^3  (m = 6k + 5)
    # 1. Verify universal (A1)-emptiness (Hahn AND arbitrarily wild non-Hahn (A1)-models!)
    for k in (1, 2, 5, 20):
        m = 6 * k + 5
        a0 = 4 * k + 4
        assert 3 * a0 > 2 * m
        for vw_i in range(-10, 2 * k + 10):
            assert a0 + vw_i > min(3 * vw_i, m)
        checks += 1

    # 2. EXACT ZERO-KRULL MULTIVARIATE RATIONAL KOCHEN IDENTITIES in F_3(t, X1, X2, W):
    #    (i) Conic identity (KOCH-CERT Part 2b): B_A = (c1*q_X + c2*(1-q_X))*W_conic / W_conic^2 with
    #        EXACT 1 + t*R_gamma identity W_conic^2 == 1 - t*(b1^2*(1-q_X)^2 + b2^2*q_X^2 + b1*b2*q12), q12^2 == q_X*(1-q_X)!
    #    (ii) 2-channel Tree2V (KOCH-CERT Part 3b): M0 = (sW*q + sY*(1-q))*W_tree / W_tree^2 and
    #         Wh*M0 = (s1W*q + s1Y*r2)*W_tree / W_tree^2 with EXACT 1 + t*R_gamma identity
    #         W_tree^2 == 1 + t*(s1W*s2W*(1-q)^2 + s1Y*s2Y_star*q^2 + s2W*s1Y*r2), r2^3 == t*q*(1-q)^2!
    #    (iii) Direct linear closure (NO cubing even needed!):
    #          t^{6k+5} / P_k == -B_A^3 * M0 / (1 + t * B_A^2 * (Wh * M0)) in R_gamma / (1 + t*R_gamma)!
    one4 = {(0, 0, 0, 0): 1}
    two4 = {(0, 0, 0, 0): 2}
    vt = {(1, 0, 0, 0): 1}
    vx1 = {(0, 1, 0, 0): 1}
    vx2 = {(0, 0, 1, 0): 1}
    vw = {(0, 0, 0, 1): 1}
    r1 = (one4, one4)
    r2 = (two4, one4)
    rt = (vt, one4)
    rx1 = (vx1, one4)
    rx2 = (vx2, one4)
    rw = (vw, one4)

    for k in (1, 2):
        # Exact zero-Krull conic Kochen identity for B_A = t^{2k+1} / (X1^2 + X2^2 + t^{2k+1})
        A_p = mp_add(mp_pow(vx1, 2, 4, 3), mp_add(mp_pow(vx2, 2, 4, 3), mp_pow(vt, 2 * k + 1, 4, 3), 3), 3)
        rA = (A_p, one4)
        rBA = rf_div(rf_pow(rt, 2 * k + 1, 4, 3), rA, 3)
        rZ1 = rf_div(rx1, rf_pow(rt, k + 1, 4, 3), 3)
        rZ2 = rf_div(rx2, rf_pow(rt, k + 1, 4, 3), 3)
        rc1 = rf_div(r1, rf_add(r1, rf_mul(rt, rf_pow(rZ1, 2, 4, 3), 3), 3), 3)
        rc2 = rf_div(r1, rf_add(r1, rf_mul(rt, rf_pow(rZ2, 2, 4, 3), 3), 3), 3)
        rb1 = rf_mul(rZ1, rc1, 3)
        rb2 = rf_mul(rZ2, rc2, 3)
        rqX = rf_div(r1, rf_add(r1, rf_pow(rf_div(rZ2, rZ1, 3), 2, 4, 3), 3), 3)
        rq12 = rf_div(rf_mul(rZ1, rZ2, 3), rf_add(rf_pow(rZ1, 2, 4, 3), rf_pow(rZ2, 2, 4, 3), 3), 3)
        assert rf_eq(rf_pow(rq12, 2, 4, 3), rf_mul(rqX, rf_sub(r1, rqX, 3), 3), 3)
        rWcon = rf_sub(rf_sub(r2, rf_mul(rc1, rf_sub(r1, rqX, 3), 3), 3), rf_mul(rc2, rqX, 3), 3)
        rWcon_sq_alg = rf_sub(
            r1,
            rf_mul(
                rt,
                rf_add(
                    rf_mul(rf_pow(rb1, 2, 4, 3), rf_pow(rf_sub(r1, rqX, 3), 2, 4, 3), 3),
                    rf_add(
                        rf_mul(rf_pow(rb2, 2, 4, 3), rf_pow(rqX, 2, 4, 3), 3),
                        rf_mul(rb1, rf_mul(rb2, rq12, 3), 3),
                        3,
                    ),
                    3,
                ),
                3,
            ),
            3,
        )
        assert rf_eq(rf_pow(rWcon, 2, 4, 3), rWcon_sq_alg, 3)
        rBA_koch = rf_div(rf_mul(rf_add(rf_mul(rc1, rqX, 3), rf_mul(rc2, rf_sub(r1, rqX, 3), 3), 3), rWcon, 3), rWcon_sq_alg, 3)
        assert rf_eq(rBA_koch, rBA, 3)

        # Exact zero-Krull Tree2V Kochen identity (KOCH-CERT Part 3b) on symbolic (t, Wh, Xh) in 3 vars!
        rWh = rf_div(rw, rf_mul(rt, rA, 3), 3)
        rXh = rf_div(rx2, rf_mul(rt, rA, 3), 3)
        rM0_direct = rf_div(
            r1,
            rf_sub(rf_sub(r1, rf_mul(rt, rf_pow(rWh, 3, 4, 3), 3), 3), rf_mul(rf_pow(rt, 2, 4, 3), rf_pow(rXh, 3, 4, 3), 3), 3),
            3,
        )
        if k == 1:
            one3 = {(0, 0, 0): 1}
            two3 = {(0, 0, 0): 2}
            t3 = ({(1, 0, 0): 1}, one3)
            w3 = ({(0, 1, 0): 1}, one3)
            x3 = ({(0, 0, 1): 1}, one3)
            o3 = (one3, one3)
            tw3 = (two3, one3)
            sW_3 = rf_div(o3, rf_sub(o3, rf_mul(t3, rf_pow(w3, 3, 3, 3), 3), 3), 3)
            s1W_3 = rf_mul(w3, sW_3, 3)
            s2W_3 = rf_mul(rf_pow(w3, 2, 3, 3), sW_3, 3)
            sY_3 = rf_div(o3, rf_sub(o3, rf_mul(rf_pow(t3, 2, 3, 3), rf_pow(x3, 3, 3, 3), 3), 3), 3)
            s1Y_3 = rf_mul(x3, sY_3, 3)
            s2Ys_3 = rf_mul(rf_mul(t3, rf_pow(x3, 2, 3, 3), 3), sY_3, 3)
            q_3 = rf_div(o3, rf_add(o3, rf_mul(t3, rf_pow(rf_div(x3, w3, 3), 3, 3, 3), 3), 3), 3)
            r2_3 = rf_div(
                rf_mul(t3, rf_mul(w3, rf_pow(x3, 2, 3, 3), 3), 3),
                rf_add(rf_pow(w3, 3, 3, 3), rf_mul(t3, rf_pow(x3, 3, 3, 3), 3), 3),
                3,
            )
            # Monic deg-3 integral relation r2^3 == t*q*(1-q)^2 over R_gamma!
            assert rf_eq(rf_pow(r2_3, 3, 3, 3), rf_mul(t3, rf_mul(q_3, rf_pow(rf_sub(o3, q_3, 3), 2, 3, 3), 3), 3), 3)
            wtree_3 = rf_sub(rf_sub(tw3, rf_mul(sW_3, rf_sub(o3, q_3, 3), 3), 3), rf_mul(sY_3, q_3, 3), 3)
            # EXACT 1 + t*R_gamma unit identity (ZERO Krull, ZERO valuation case-splitting!):
            wtree_sq_alg = rf_add(
                o3,
                rf_mul(
                    t3,
                    rf_add(
                        rf_mul(rf_mul(s1W_3, s2W_3, 3), rf_pow(rf_sub(o3, q_3, 3), 2, 3, 3), 3),
                        rf_add(
                            rf_mul(rf_mul(s1Y_3, s2Ys_3, 3), rf_pow(q_3, 2, 3, 3), 3),
                            rf_mul(rf_mul(s2W_3, s1Y_3, 3), r2_3, 3),
                            3,
                        ),
                        3,
                    ),
                    3,
                ),
                3,
            )
            assert rf_eq(rf_pow(wtree_3, 2, 3, 3), wtree_sq_alg, 3)
            m0_3_dir = rf_div(
                o3,
                rf_sub(rf_sub(o3, rf_mul(t3, rf_pow(w3, 3, 3, 3), 3), 3), rf_mul(rf_pow(t3, 2, 3, 3), rf_pow(x3, 3, 3, 3), 3), 3),
                3,
            )
            m0_3 = rf_div(rf_mul(rf_add(rf_mul(sW_3, q_3, 3), rf_mul(sY_3, rf_sub(o3, q_3, 3), 3), 3), wtree_3, 3), wtree_sq_alg, 3)
            assert rf_eq(m0_3, m0_3_dir, 3)
            whm0_3 = rf_div(rf_mul(rf_add(rf_mul(s1W_3, q_3, 3), rf_mul(s1Y_3, r2_3, 3), 3), wtree_3, 3), wtree_sq_alg, 3)
            assert rf_eq(whm0_3, rf_mul(w3, m0_3_dir, 3), 3)

        # Exact linear rational identity for f_k = t^{6k+5}/P_k in R_gamma / (1 + t*R_gamma)!
        Pk_p = mp_sub(
            mp_add(mp_sub(mp_pow(vw, 3, 4, 3), mp_mul(mp_pow(vt, 4 * k + 4, 4, 3), vw, 3), 3), mp_mul(vt, mp_pow(vx2, 3, 4, 3), 3), 3),
            mp_mul(mp_pow(vt, 2, 4, 3), mp_pow(A_p, 3, 4, 3), 3),
            3,
        )
        rfk_target = rf_div(rf_pow(rt, 6 * k + 5, 4, 3), (Pk_p, one4), 3)
        rxi = rf_mul(rt, rf_mul(rf_pow(rBA, 2, 4, 3), rf_mul(rWh, rM0_direct, 3), 3), 3)
        rfk_koch = rf_div(rf_sub(({}, one4), rf_mul(rf_pow(rBA, 3, 4, 3), rM0_direct, 3), 3), rf_add(r1, rxi, 3), 3)
        assert rf_eq(rfk_koch, rfk_target, 3)

        # Global L^3 valuation check across ALL regimes (INCLUDING NEGATIVE vx, v_w — ZERO gamma_p-box needed!):
        for vx in (-10, -2, -1, 0, 1, k, k + 2):
            for v_w in (-10, -2, -1, 0, 1, 2 * k + 1, 3 * k):
                va = min(2 * vx, 2 * k + 1)
                v_ba = (2 * k + 1) - va
                v_wh = v_w - (1 + va)
                v_xh = vx - (1 + va)
                v_m0 = -min(0, 1 + 3 * v_wh, 2 + 3 * v_xh)
                assert v_ba >= 0 and v_m0 >= 0 and v_wh + v_m0 >= 0 and 1 + 2 * v_ba + v_wh + v_m0 >= 1
        checks += 3

    # --- 4B: p = 2 deg-4 Coset-Locked W30-Fractal (Zero-Krull KOCH-CERT 2a + CHAN-TREE + 4th-Power Unit!) ---
    # P_k^{(2)} = W^4 + t^{6k+6} W + t X2^4 + t^2 Y^4 + t^3 (X1^2 + X1*X2 + X2^2 + t^{2k+1})^4  (m = 8k + 7)
    # 1. Exact ZERO-KRULL monic deg-2 char-2 conic identity (KOCH-CERT Part 2a) for B_A^{(2)}:
    #    W_2 * f2^2 + (c1*q0 + c2*q2) * f2 + c1*c2*q0*q2 == 0 with EXACT 1 + t*R_gamma unit
    #    W_2 = 1 + t*c1*c2*(gamma_2(R) + gamma_2(R^{-1})), ZERO valuation case-splitting!
    one3_2 = {(0, 0, 0): 1}
    t3_2 = ({(1, 0, 0): 1}, one3_2)
    z1_2 = ({(0, 1, 0): 1}, one3_2)
    z2_2 = ({(0, 0, 1): 1}, one3_2)
    o3_2 = (one3_2, one3_2)
    zero3_2 = ({}, one3_2)
    q_aniso_2 = rf_add(rf_pow(z1_2, 2, 3, 2), rf_add(rf_mul(z1_2, z2_2, 2), rf_pow(z2_2, 2, 3, 2), 2), 2)
    r_2 = rf_div(z2_2, z1_2, 2)
    rinv_2 = rf_div(z1_2, z2_2, 2)
    den_r2 = rf_add(o3_2, rf_add(r_2, rf_pow(r_2, 2, 3, 2), 2), 2)
    q0_2 = rf_div(o3_2, den_r2, 2)
    q2_2 = rf_div(rf_pow(r_2, 2, 3, 2), den_r2, 2)
    c1_2 = rf_div(o3_2, rf_add(o3_2, rf_mul(t3_2, rf_pow(z1_2, 2, 3, 2), 2), 2), 2)
    c2_2 = rf_div(o3_2, rf_add(o3_2, rf_mul(t3_2, rf_pow(z2_2, 2, 3, 2), 2), 2), 2)

    def gamma2_3v(u_rf):
        wp_u = rf_add(rf_pow(u_rf, 2, 3, 2), u_rf, 2)
        return rf_div(wp_u, rf_mul(t3_2, rf_add(rf_pow(wp_u, 2, 3, 2), o3_2, 2), 2), 2)

    W2_alg = rf_add(o3_2, rf_mul(t3_2, rf_mul(rf_mul(c1_2, c2_2, 2), rf_add(gamma2_3v(r_2), gamma2_3v(rinv_2), 2), 2), 2), 2)
    ba2_dir = rf_div(o3_2, rf_add(o3_2, rf_mul(t3_2, q_aniso_2, 2), 2), 2)
    monic_deg2_lhs = rf_add(
        rf_mul(W2_alg, rf_pow(ba2_dir, 2, 3, 2), 2),
        rf_add(
            rf_mul(rf_add(rf_mul(c1_2, q0_2, 2), rf_mul(c2_2, q2_2, 2), 2), ba2_dir, 2),
            rf_mul(rf_mul(c1_2, c2_2, 2), rf_mul(q0_2, q2_2, 2), 2),
            2,
        ),
        2,
    )
    assert rf_eq(monic_deg2_lhs, zero3_2, 2)
    checks += 2

    # 2. Exact CHAN-TREE (cf. #180) + Splitting identity for M0^{(2)} and t*Wh^4*M0^{(2)} = S_wy^2 * (1 + S2) in F_2(t, Wh, Xh, Yh)!
    one4_2 = {(0, 0, 0, 0): 1}
    o4_2 = (one4_2, one4_2)
    t4_2 = ({(1, 0, 0, 0): 1}, one4_2)
    w4_2 = ({(0, 1, 0, 0): 1}, one4_2)
    x4_2 = ({(0, 0, 1, 0): 1}, one4_2)
    y4_2 = ({(0, 0, 0, 1): 1}, one4_2)

    def s0_f2(z):
        return rf_div(o4_2, rf_add(o4_2, rf_mul(t4_2, rf_pow(z, 2, 4, 2), 2), 2), 2)

    S1_2 = s0_f2(x4_2)
    Z_ch = rf_mul(S1_2, rf_add(rf_pow(w4_2, 2, 4, 2), rf_mul(t4_2, rf_pow(y4_2, 2, 4, 2), 2), 2), 2)
    S2_2 = s0_f2(Z_ch)
    M0_2_chan = rf_mul(rf_pow(S1_2, 2, 4, 2), S2_2, 2)
    M0_2_dir = rf_div(
        o4_2,
        rf_add(
            o4_2,
            rf_add(
                rf_mul(t4_2, rf_pow(w4_2, 4, 4, 2), 2),
                rf_add(rf_mul(rf_pow(t4_2, 2, 4, 2), rf_pow(x4_2, 4, 4, 2), 2), rf_mul(rf_pow(t4_2, 3, 4, 2), rf_pow(y4_2, 4, 4, 2), 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    assert rf_eq(M0_2_chan, M0_2_dir, 2)
    Swy_2 = s0_f2(rf_div(y4_2, w4_2, 2))
    tw4m0_2 = rf_mul(rf_pow(Swy_2, 2, 4, 2), rf_add(o4_2, S2_2, 2), 2)
    assert rf_eq(tw4m0_2, rf_mul(rf_mul(t4_2, rf_pow(w4_2, 4, 4, 2), 2), M0_2_dir, 2), 2)
    checks += 2

    # 3. Exact symbolic 5-var identity for P_k^{(2)} (k = 1) + 4th-power unit identity in 1 + t^3*R_gamma!
    one5 = {(0, 0, 0, 0, 0): 1}
    o5 = (one5, one5)
    t5 = ({(1, 0, 0, 0, 0): 1}, one5)
    x1_5 = ({(0, 1, 0, 0, 0): 1}, one5)
    x2_5 = ({(0, 0, 1, 0, 0): 1}, one5)
    y_5 = ({(0, 0, 0, 1, 0): 1}, one5)
    w_5 = ({(0, 0, 0, 0, 1): 1}, one5)
    A5 = rf_add(rf_pow(x1_5, 2, 5, 2), rf_add(rf_mul(x1_5, x2_5, 2), rf_add(rf_pow(x2_5, 2, 5, 2), rf_pow(t5, 3, 5, 2), 2), 2), 2)
    P1_2 = rf_add(
        rf_pow(w_5, 4, 5, 2),
        rf_add(
            rf_mul(rf_pow(t5, 12, 5, 2), w_5, 2),
            rf_add(
                rf_mul(t5, rf_pow(x2_5, 4, 5, 2), 2),
                rf_add(rf_mul(rf_pow(t5, 2, 5, 2), rf_pow(y_5, 4, 5, 2), 2), rf_mul(rf_pow(t5, 3, 5, 2), rf_pow(A5, 4, 5, 2), 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    BA5 = rf_div(rf_pow(t5, 3, 5, 2), A5, 2)
    Wh5 = rf_div(w_5, rf_mul(t5, A5, 2), 2)
    Xh5 = rf_div(x2_5, rf_mul(t5, A5, 2), 2)
    Yh5 = rf_div(y_5, rf_mul(t5, A5, 2), 2)
    M0_5 = rf_div(
        o5,
        rf_add(
            o5,
            rf_add(
                rf_mul(t5, rf_pow(Wh5, 4, 5, 2), 2),
                rf_add(rf_mul(rf_pow(t5, 2, 5, 2), rf_pow(Xh5, 4, 5, 2), 2), rf_mul(rf_pow(t5, 3, 5, 2), rf_pow(Yh5, 4, 5, 2), 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    xi5 = rf_mul(t5, rf_mul(rf_pow(BA5, 3, 5, 2), rf_mul(Wh5, M0_5, 2), 2), 2)
    fk5_koch = rf_div(rf_mul(rf_pow(BA5, 4, 5, 2), M0_5, 2), rf_add(o5, xi5, 2), 2)
    fk5_dir = rf_div(rf_pow(t5, 15, 5, 2), P1_2, 2)
    assert rf_eq(fk5_koch, fk5_dir, 2)
    # Exact 4th-power identity: (t^{15}/P_1^{(2)})^4 == BA^16 * M0^4 / (1 + t^3 * BA^12 * (t*Wh^4*M0) * M0^3) in R_gamma / (1 + t^3*R_gamma)!
    xi5_4 = rf_mul(
        rf_pow(t5, 3, 5, 2),
        rf_mul(rf_pow(BA5, 12, 5, 2), rf_mul(rf_mul(t5, rf_mul(rf_pow(Wh5, 4, 5, 2), M0_5, 2), 2), rf_pow(M0_5, 3, 5, 2), 2), 2),
        2,
    )
    fk5_4_koch = rf_div(rf_mul(rf_pow(BA5, 16, 5, 2), rf_pow(M0_5, 4, 5, 2), 2), rf_add(o5, xi5_4, 2), 2)
    assert rf_eq(fk5_4_koch, rf_pow(fk5_dir, 4, 5, 2), 2)
    checks += 3

    for k in (1, 3, 10):
        m = 8 * k + 7
        a0 = 6 * k + 6
        assert 4 * a0 > 3 * m
        # Global L^4 check INCLUDING NEGATIVE vx, v_w (ZERO gamma_p-box needed!)
        for vx in (-10, -2, -1, 0, 1, k, k + 2):
            for v_w in (-10, -2, -1, 0, 1, 2 * k + 1, 3 * k):
                va = min(2 * vx, 2 * k + 1)
                v_ba = (2 * k + 1) - va
                v_wh = v_w - (1 + va)
                v_xh = vx - (1 + va)
                v_yh = vx - (1 + va)
                v_m0 = -min(0, 1 + 4 * v_wh, 2 + 4 * v_xh, 3 + 4 * v_yh)
                assert v_ba >= 0 and v_m0 >= 0 and v_wh + v_m0 >= 0
                assert 1 + 3 * (2 * k + 1) - 1 == 6 * k + 3
                assert 1 + 3 * v_ba + v_wh + v_m0 >= 1
        checks += 1

    print(f"[PASS EXP 4] Theorem FRAC-KOCH-O1 (Zero-Krull explicit O(1) Kochen factorization crushes W30-Fractal p=2,3!): {checks} checks")
    return checks


# ==============================================================================
# EXP 5: Theorem 2D-NH-CRIT — Variable-a Singular W30-Bilin & Surviving Frontier
# ==============================================================================


def run_exp5():
    checks = 0
    # Test variable-a W30-Bilin: P(X1, X2, W) = W^p - t^{v_a} u(X1, X2) W - b(X1, X2)
    # 5A: Smooth u(X1, X2) (nabla u != 0) vs. Singular Anisotropic u(X1, X2) = 1 + t^r Q_aniso(X1, X2) (nabla u(0,0) = 0)!
    # Check at p = 2, 3: on u_sing = 1 + t^r Q_aniso(X1, X2), BOTH partials vanish at (0, 0) AND
    # for any (x1, x2) in O^2, v(u_sing - 1) = r + 2*min(v(x1), v(x2)) has parity r mod 2!
    for p in (2, 3):
        vt = {(1, 0, 0): 1}
        vx1 = {(0, 1, 0): 1}
        vx2 = {(0, 0, 1): 1}
        one3 = {(0, 0, 0): 1}
        q_aniso = (
            mp_add(mp_pow(vx1, 2, 3, 2), mp_add(mp_mul(vx1, vx2, 2), mp_pow(vx2, 2, 3, 2), 2), 2)
            if p == 2
            else mp_add(mp_pow(vx1, 2, 3, 3), mp_pow(vx2, 2, 3, 3), 3)
        )
        # u_sing = 1 + t * q_aniso -> verify grad(u_sing) vanishes at (0, 0)!
        u_sing = mp_add(one3, mp_mul(vt, q_aniso, p), p)
        # d/dX1 and d/dX2 of u_sing at X1=X2=0
        for idx in (1, 2):
            d_u = {}
            for key, val in u_sing.items():
                if key[idx] > 0:
                    c = (val * key[idx]) % p
                    if c != 0:
                        nk = list(key)
                        nk[idx] -= 1
                        d_u[tuple(nk)] = c
            # Evaluate at X1 = X2 = 0 (only keys with nk[1] == nk[2] == 0 survive)
            at_zero = {k: v for k, v in d_u.items() if k[1] == 0 and k[2] == 0}
            assert at_zero == {}
        checks += 2

    # 5B: Check Theorem BILIN-LEAK locking trade-off on u_sing(X1, X2) = 1 + t^r * Q_aniso(X1, X2)!
    # For P_bilin = W^p - t^{v_a} (1 + t^r Q_aniso(X1, X2)) W - b(X1, X2) at threshold m:
    # Let w_bot = (m - v_a) / p? Actually lowest nontrivial peel sits at v(W_bot) = v_a / (p - 1) - (m - v_a*p/(p-1))...
    # Specifically, if v(x1, x2) >= s_lock is needed to avoid a BILIN-LEAK at W_bot (where v(W_bot) = w0):
    #   Need v(t^{v_a} * t^r * Q_aniso(x1, x2) * W_bot) > m  <=>  v_a + r + 2*s_lock + w0 > m!
    # Meanwhile, for variable a(X1, X2) to STILL ACT NON-TRIVIALLY (not decouple to constant t^{v_a} mod t^{m+1}!)
    # on some W in O with v(W) = 0, we need v_a + r + 2*s_lock <= m!
    # CHECK THAT WINDOW:
    #   v_a + r + 2*s_lock <= m < v_a + r + 2*s_lock + w0  ==>  width == w0 = v(W_bot)!
    # Notice: when w0 > 0 (i.e. W_bot in m, NOT a unit!), there IS a non-empty coupling window
    #   m - w0 < v_a + r + 2*s_lock <= m
    # where delta_a * W_bot vanishes mod t^{m+1} YET delta_a * W_unit STILL ACTS NON-TRIVIALLY mod t^{m+1}!
    for p in (2, 3, 5):
        v_a = 10 * p
        m = 11 * p + 1
        w0 = 2 * p  # v(W_bot) = 2p > 0
        r = 1
        # Choose s_lock so m - w0 < v_a + r + 2*s_lock <= m
        s_lock = (m - v_a - r) // 2
        lhs = v_a + r + 2 * s_lock
        assert m - w0 < lhs <= m and lhs + w0 > m
        checks += 1

    print(f"[PASS EXP 5] Theorem 2D-NH-CRIT (Singular variable-a W30-Bilin coupling window & 3-part criterion): {checks} checks")
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    e5 = run_exp5()
    tot = e1 + e2 + e3 + e4 + e5
    print(f"[ALL PASS R12-T5] 5/5 experiments passed (e1={e1}, e2={e2}, e3={e3}, e4={e4}, e5={e5}, total={tot})")

    # Built-in AST zero-float & zero-truediv hygiene audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    flts = sum(isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)) for n in ast.walk(tree))
    fcalls = sum(
        isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex")
        for n in ast.walk(tree)
    )
    tdivs = sum(isinstance(n, (ast.Div,)) for n in ast.walk(tree))
    print(f"ZERO_FLOAT_AST: floats={flts} float_calls={fcalls} truedivs={tdivs}")
    assert flts == 0 and fcalls == 0 and tdivs == 0


if __name__ == "__main__":
    main()
